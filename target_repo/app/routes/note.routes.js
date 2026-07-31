module.exports = (app) => {
    const notes = require('../controllers/note.controller.js');

    // IMPORTANT: Place specific routes before more general ones to avoid conflicts
    // Search Notes by title, content, or tags
    app.get('/notes/search', notes.search);

    // Create a new Note
    app.post('/notes', notes.create);

    // Retrieve all Notes
    app.get('/notes', notes.findAll);

    // Retrieve a single Note with noteId
    app.get('/notes/:noteId', notes.findOne);

    // Update a Note with noteId
    app.put('/notes/:noteId', notes.update);

    // Delete a Note with noteId
    app.delete('/notes/:noteId', notes.delete);
}
