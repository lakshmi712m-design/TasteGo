# Task 4 — Database Setup

Work on Task 4 from README.md.

**Goal**: Implement MySQL database setup and Flask-MySQL connection for the Online Food Delivery Platform application.

## Project structure:
```
exskilence_project/
- models/
- routes/
- utils/
- errors/
- static/
- templates/
- config.py
- extensions.py
- app.py
- .env
- requirements.txt
- README.md
```

## Tasks to implement:

### 1. Create Database
- Create MySQL database named `food_delivery`
- Use MySQL Workbench or command line

### 2. Install MySQL Dependencies
- Update `requirements.txt` with MySQL connector and Flask-SQLAlchemy

### 3. Connect Flask to MySQL
- Update `.env` with database credentials
- Configure `config.py` with SQLALCHEMY_DATABASE_URI
- Initialize SQLAlchemy in `extensions.py`

### 4. Test DB Connection
- Update `app.py` to initialize database extension
- Create simple test table in models folder
- Add test database route to verify connection works

## Constraints:
- Only create test table - no business tables yet
- Focus only on database connectivity verification
- Do not implement authentication or business logic
- Ensure connection pooling for production readiness

## Important CC Instruction
- **Required field validation** on test forms
- **Simple error messages** using Flask flash
- **Prevent empty submissions** - server-side validation required

## Expected Outcome:
- MySQL database `food_delivery` created successfully
- Flask-SQLAlchemy connection established and working
- Test table created and accessible
- Test route confirms full database read/write operations
- Application starts without database errors

## After implementing:
- Apply the changes
- List created/modified files
- Test: `python app.py` → Visit test database route
- Verify records appear in MySQL Workbench

***

## 📝 Quick Notes Summary

1. **Database foundation**: MySQL `food_delivery` DB + Flask-SQLAlchemy
2. **Test-first approach**: Verify connection before business models
3. **Production config**: Connection pooling from Task 4 start
4. **Validation mindset**: Server-side checks on all forms
5. **App factory integration**: Database properly initialized
6. **Ready for Task 5**: Auth system builds on working DB connection
