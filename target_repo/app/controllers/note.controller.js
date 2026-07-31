const Note = require('../models/note.model.js');

// Helper function to process tags from request body
const processTags = (tagsInput) => {
    if (Array.isArray(tagsInput)) {
        return tagsInput.map(tag => String(tag).trim()).filter(tag => tag.length > 0);
    } else if (typeof tagsInput === 'string') {
        return tagsInput.split(',').map(tag => tag.trim()).filter(tag => tag.length > 0);
    }
    return [];
};

// Create and Save a new Note
exports.create = (req, res) => {
    // Validate request
    if(!req.body.content) {
        return res.status(400).send({
            message: "Note content can not be empty"
        });
    }

    // Create a Note
    const note = new Note({
        title: req.body.title || "Untitled Note",
        content: req.body.content,
        tags: processTags(req.body.tags) // Process tags for creation
    });

    // Save Note in the database
    note.save()
    .then(data => {
        res.send(data);
    }).catch(err => {
        res.status(500).send({
            message: err.message || "Some error occurred while creating the Note."
        });
    });
};

// Retrieve and return all notes from the database.
exports.findAll = (req, res) => {
    Note.find()
    .then(notes => {
        res.send(notes);
    }).catch(err => {
        res.status(500).send({
            message: err.message || "Some error occurred while retrieving notes."
        });
    });
};

// Find a single note with a noteId
exports.findOne = (req, res) => {
    Note.findById(req.params.noteId)
    .then(note => {
        if(!note) {
            return res.status(404).send({
                message: "Note not found with id " + req.params.noteId
            });
        }
        res.send(note);
    }).catch(err => {
        if(err.kind === 'ObjectId') {
            return res.status(404).send({
                message: "Note not found with id " + req.params.noteId
            });
        }
        return res.status(500).send({
            message: "Error retrieving note with id " + req.params.noteId
        });
    });
};

// Update a note identified by the noteId in the request
exports.update = (req, res) => {
    // Validate Request
    if(!req.body.content) {
        return res.status(400).send({
            message: "Note content can not be empty"
        });
    }

    const updateFields = {
        title: req.body.title || "Untitled Note",
        content: req.body.content
    };

    // Only update tags if provided in the request body, allowing for explicit empty array to remove tags
    if (req.body.tags !== undefined) {
        updateFields.tags = processTags(req.body.tags); // Process tags for update
    }

    // Find note and update it with the request body
    Note.findByIdAndUpdate(req.params.noteId, updateFields, {new: true})
    .then(note => {
        if(!note) {
            return res.status(404).send({
                message: "Note not found with id " + req.params.noteId
            });
        }
        res.send(note);
    }).catch(err => {
        if(err.kind === 'ObjectId') {
            return res.status(404).send({
                message: "Note not found with id " + req.params.noteId
            });
        }
        return res.status(500).send({
            message: "Error updating note with id " + req.params.noteId
        });
    });
};

// Delete a note with the specified noteId in the request
exports.delete = (req, res) => {
    Note.findByIdAndRemove(req.params.noteId)
    .then(note => {
        if(!note) {
            return res.status(404).send({
                message: "Note not found with id " + req.params.noteId
            });
        }
        res.send({message: "Note deleted successfully!"});
    }).catch(err => {
        if(err.kind === 'ObjectId' || err.name === 'NotFound') {
            return res.status(404).send({
                message: "Note not found with id " + req.params.noteId
            });
        }
        return res.status(500).send({
            message: "Could not delete note with id " + req.params.noteId
        });
    });
};

// Search notes by title, content, or tags
exports.search = (req, res) => {
    const { title, content, tags } = req.query;
    const conditions = {};
    const orConditions = [];

    // Search by title (case-insensitive regex)
    if (title) {
        orConditions.push({ title: { $regex: title, $options: 'i' } });
    }

    // Search by content (case-insensitive regex)
    if (content) {
        orConditions.push({ content: { $regex: content, $options: 'i' } });
    }

    // If there are title or content search terms, add them to $or condition
    if (orConditions.length > 0) {
        conditions.$or = orConditions;
    }

    // Search by tags ($in operator)
    if (tags) {
        const tagsArray = tags.split(',').map(tag => tag.trim()).filter(tag => tag.length > 0);
        if (tagsArray.length > 0) {
            // If $or conditions exist, we need to combine them with $and
            // For simplicity, we assume if tags are provided, they must be present
            // alongside any title/content search. If only tags, it's a direct tag search.
            if (conditions.$or) {
                // If both $or (title/content) and tags are present, combine with $and
                conditions.$and = [ { $or: conditions.$or }, { tags: { $in: tagsArray } } ];
                delete conditions.$or; // Remove the original $or to avoid conflict
            } else {
                // Only tags provided, direct search
                conditions.tags = { $in: tagsArray };
            }
        }
    }

    // If no search parameters are provided, return a 400 error
    if (Object.keys(conditions).length === 0) {
        return res.status(400).send({
            message: "Please provide at least one search parameter (title, content, or tags)."
        });
    }

    Note.find(conditions)
        .then(notes => {
            res.send(notes);
        })
        .catch(err => {
            res.status(500).send({
                message: err.message || "Some error occurred while searching for notes."
            });
        });
};
