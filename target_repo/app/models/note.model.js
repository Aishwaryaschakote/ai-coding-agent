const mongoose = require('mongoose');

const NoteSchema = mongoose.Schema({
    title: String,
    content: String,
    tags: {
        type: [String], // Array of strings to store tags
        default: [] // Default to an empty array if no tags are provided
    }
}, {
    timestamps: true
});

module.exports = mongoose.model('Note', NoteSchema);
