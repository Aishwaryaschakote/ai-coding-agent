# EasyNotes Application

Build a Restful CRUD API for a simple Note-Taking application using Node.js, Express and MongoDB.

## Features:
- Create, Read, Update, Delete Notes
- **Organize notes with tags**
- **Search notes by title, content, or tags**

## Steps to Setup

1. Install dependencies

bash
npm install


2. Run Server

bash
node server.js


You can browse the apis at <http://localhost:3000>

## API Endpoints

- `POST /notes` - Create a new note. Supports `title`, `content`, and `tags` (array of strings).
- `GET /notes` - Retrieve all notes. Supports query parameters for search and filtering:
    - `GET /notes?search=keyword` - Search notes by keyword in `title`, `content`, or `tags`.
    - `GET /notes?tag=work` - Filter notes by a specific tag.
    - `GET /notes?search=meeting&tag=urgent` - Combine search and tag filters.
- `GET /notes/:noteId` - Retrieve a single note by ID.
- `PUT /notes/:noteId` - Update a note by ID. Supports `title`, `content`, and `tags`.
- `DELETE /notes/:noteId` - Delete a note by ID.


## Tutorial
You can find the tutorial for this application at [The CalliCoder Blog](https://www.callicoder.com) - 

<https://www.callicoder.com/node-js-express-mongodb-restful-crud-api-tutorial/>
