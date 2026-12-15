# API Project Rubric

## Design (20 points)

Answer all 16 questions from the guide:
- [ ] Q1-4: Project vision (name, description, users, problem)
- [ ] Q5-7: Data design (types, fields, field types)
- [ ] Q8-12: Endpoints (URLs, all CRUD, request/response format)
- [ ] Q13-16: Structure (folder layout, dependencies, models, sample data)

---

## Setup (10 points)

- [ ] Folder structure created
- [ ] All files created (5 files in correct locations)
- [ ] Dependencies installed
- [ ] `app/__init__.py` works (app factory with blueprints)
- [ ] `seed.py` runs without errors

---

## Models (15 points)

For each resource (2 minimum):
- [ ] Model class with all fields
- [ ] `__init__` method
- [ ] `to_dict()` method
- [ ] `createdAt` timestamp

---

## Routes (35 points)

For each resource (2 minimum), all 5 work:
- [ ] `GET /resource` - returns all (array)
- [ ] `GET /resource/<id>` - returns one (object)
- [ ] `POST /resource` - creates (201 + object)
- [ ] `PUT /resource/<id>` - updates (200 + object)
- [ ] `DELETE /resource/<id>` - deletes (204)

**Status codes correct?** ✅

---

## Testing (15 points)

- [ ] Server starts: `python run.py` ✅
- [ ] All 5 routes tested with curl
- [ ] All endpoints return correct JSON format
- [ ] All endpoints tested for each resource

---

## Code Quality (5 points)

- [ ] Code matches guide patterns
- [ ] Clean and readable
- [ ] No errors or warnings

---

## Total: 100 points

**Required:** At least 2 resources with all 5 CRUD endpoints each.
