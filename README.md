# Project Name

> Full-Stack Web Application with Flask, GraphQL, and React



## Author

**Mulaijm Ali** – Full-Stack Software Engineer  
Email: _mulajimaliofficial@gmail.com_  

---

## Copyright
    © 2025 Mulaijm Ali. All rights reserved.
    Author: Mulaijm Ali


## Introduction

This project is a **Full-Stack Web Application** built using:

- **Backend**: Flask, Graphene (GraphQL), SQLAlchemy  
- **Frontend**: React.js, GraphiQL IDE for testing GraphQL APIs  
- **Database**: PostgreSQL / SQLite (configurable)  
- **Other**: Flask-CORS for cross-origin requests, Alembic for database migrations  

The application is structured in a **modular, feature-wise folder architecture**, allowing easy scalability and maintainability.  

Key features include:

- GraphQL APIs with Queries & Mutations  
- Interactive GraphiQL IDE for API testing  
- Dynamic configuration for multiple environments (dev, production)  
- Auto-reloading Flask server for fast development  

---

### to test the query
    query Hello($name: String!){
        hello(name: $name)
    }

    {
        "name": "Ali"
    }
