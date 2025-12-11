# Design Document
## 1. Architecture
The project follows a simple 3-layer architecture:
React Frontend → Flask Backend → SQLite Database
↓
Local uploads/

- **Frontend (React):** Handles user interface, file upload, listing, download link, and delete actions.
- **Backend (Flask):** Validates uploads, stores files in the local `uploads/` folder, and manages database operations.
- **Database (SQLite):** Stores metadata about the uploaded documents.

---

## 2. Stack Choices

### **Frontend**
- React (UI)
- Axios (API communication)

**Reason:** Easy to build, good component structure, simplest for file uploads.

### **Backend**
- Python Flask

**Reason:** Lightweight, fast to implement, built-in support for file uploads.

### **Database**
- SQLite

**Reason:** Local implementation, no external server needed, easy to set up.

---

## 3. Answered Questions

### **Where are files stored?**
Files are stored locally inside the `backend/uploads/` directory.

### **How is validation handled?**
Frontend only accepts PDF files.  
Backend stores whatever is uploaded, assuming the frontend ensures validation.

### **What metadata is stored?**
- id  
- filename  
- filepath  
- filesize  
- created_at

### **What happens on delete?**
Backend deletes:
1. The physical file from `uploads/`
2. The corresponding database entry from `documents` table

### **Does the system allow downloading files?**
Yes, backend returns the file by ID using `send_file`.


## 4. API Specification

### **POST /upload**
Uploads a PDF file.

### **GET /documents**
Returns all document metadata.

### **GET /download/<id>**
Downloads file based on document ID.

### **DELETE /delete/<id>**
Deletes file + record.

## 5. Assumptions

- Only PDF files are expected (frontend validated).
- File names may overwrite existing files.
- No authentication is required.
- This is a local-only implementation.
- Metadata stored only after successful file save.

