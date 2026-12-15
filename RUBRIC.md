# API Project Rubric

## Design Phase (20 points)

- [ ] Project name and description defined
- [ ] Target users identified
- [ ] Problem statement written
- [ ] Data types identified (2-3 resources)
- [ ] Fields defined for each data type
- [ ] Data types specified (String, Integer, DateTime, etc.)
- [ ] All endpoints mapped (GET, POST, PUT, DELETE)
- [ ] Request bodies documented (POST, PUT)
- [ ] Response bodies documented (GET)
- [ ] Folder structure planned
- [ ] Dependencies listed
- [ ] Model classes outlined (pseudo-code)
- [ ] Sample data prepared (3+ records per type)
- [ ] Design document completed
- [ ] Self-check review completed (all YES)

---

## Setup Phase (10 points)

- [ ] Project folder created
- [ ] `app/` subfolder created
- [ ] All files created (\_\_init\_\_.py, models.py, routes.py, run.py, seed.py, requirements.txt)
- [ ] Dependencies installed with `pip install -r requirements.txt`
- [ ] Flask app factory created in `app/__init__.py`
- [ ] Database configured
- [ ] Blueprints registered

---

## Models Phase (15 points)

- [ ] First model class created with all fields
- [ ] `__init__` method implemented
- [ ] `to_dict()` method implemented
- [ ] All remaining model classes created
- [ ] All models have proper `__init__` methods
- [ ] All models have `to_dict()` methods
- [ ] `createdAt` timestamp added to all models
- [ ] Models match design document

---

## Routes Phase (25 points)

- [ ] Blueprint created for first resource
- [ ] GET all endpoint implemented
- [ ] GET by ID endpoint implemented
- [ ] POST endpoint implemented
- [ ] PUT endpoint implemented
- [ ] DELETE endpoint implemented
- [ ] Blueprints created for all remaining resources
- [ ] All CRUD endpoints implemented for each resource
- [ ] Request data extracted correctly
- [ ] Response formatted as JSON
- [ ] Status codes correct (200, 201, 204)
- [ ] Routes match design document

---

## Database Phase (10 points)

- [ ] `seed.py` created
- [ ] Sample data added for first resource
- [ ] Sample data added for all resources
- [ ] Database cleared and reseeded without errors
- [ ] `api.db` file created
- [ ] Sample data matches design document

---

## Testing Phase (15 points)

- [ ] Server starts without errors (`python run.py`)
- [ ] GET all returns JSON array
- [ ] GET by ID returns single JSON object
- [ ] POST creates new record (201 status)
- [ ] PUT updates existing record (200 status)
- [ ] DELETE removes record (204 status)
- [ ] All tests pass for first resource
- [ ] All tests pass for remaining resources
- [ ] All endpoints return correct data format

---

## Code Quality (5 points)

- [ ] Code follows the patterns from BUILD_GUIDE
- [ ] No one-liner for loops (expanded to multiple lines)
- [ ] Models use `__init__` format
- [ ] No unnecessary error handling
- [ ] Code is readable and simple

---

## Total: 100 points

**Scoring:**
- 90-100: Excellent - All requirements met
- 80-89: Good - Most requirements met
- 70-79: Satisfactory - Many requirements met
- Below 70: Needs Improvement - Use BUILD_GUIDE to review and fix
