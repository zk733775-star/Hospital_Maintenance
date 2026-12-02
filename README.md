# Hospital Maintenance Management System (HMMS)

## 1. Project Name

**Hospital Maintenance Management System (HMMS)**

## 2. Project Description

The Hospital Maintenance Management System (HMMS) is an Odoo-based application designed to manage hospital equipment and maintenance activities.

It will help hospital staff manage equipment, report technical problems, schedule preventive maintenance, and handle repair operations.

The main objective is to reduce equipment failures, minimize downtime, and keep hospital equipment in good working condition.

## 3. Technologies Used

- Odoo 19 Community
- Python
- PostgreSQL
- XML
- HTML and CSS
- JavaScript
- Git and GitHub
- Ubuntu Linux

## 4. Module Directory Structure

```text
hospital_maintenance/
│
├── __init__.py
├── __manifest__.py
├── README.md
│
├── models/
│   └── __init__.py
│
├── security/
│   ├── security_groups.xml
│   └── ir.model.access.csv
│
├── views/
│
├── data/
│
├── controllers/
│   └── __init__.py
│
├── wizard/
│   └── __init__.py
│
├── report/
│
└── static/
    └── src/
```

## 5. Installation Requirements

Before installing the module, ensure that the following requirements are met:

- Odoo 19 Community is installed and configured.
- PostgreSQL is installed and running.
- Required Python dependencies are installed.
- The `hospital_maintenance` module is placed inside the custom addons directory.

### Installation Steps

1. Copy the `hospital_maintenance` folder into your Odoo custom addons directory.
2. Open the Odoo configuration file.
3. Add the custom addons directory to the `addons_path` configuration.
4. Restart the Odoo server.
5. Open Odoo in your web browser.
6. Enable Developer Mode.
7. Navigate to the **Apps** menu.
8. Click **Update Apps List**.
9. Search for **Hospital Maintenance Management System**.
10. Click **Install**.

## 6. Current Functionality

The module currently provides the initial structure for the Hospital Maintenance Management System.

- Basic Odoo module structure has been created.
- Module manifest has been configured.
- Python package initialization files have been created.
- Directories for models, security, views, data, controllers, wizards, reports, and static assets have been prepared.
- The initial module is ready for installation in Odoo 19.

**Note:** Equipment management and maintenance workflows have not yet been implemented.

## 7. Future Development Plans

The following features are planned for future development:

1. Hospital equipment and category management.
2. Maintenance team and technician management.
3. Preventive maintenance scheduling.
4. Corrective maintenance and fault reporting.
5. Maintenance requests and work orders.
6. Spare parts management using Odoo Inventory.
7. User roles, access rights, and record rules.
8. Maintenance reports and dashboard.
9. REST API integration.
10. Testing and technical documentation.

## 8. Project Information

| Item | Details |
|---|---|
| Project Name | Hospital Maintenance Management System |
| Short Name | HMMS |
| Odoo Version | 19 Community |
| Current Stage | Initial Module Setup |
| Developer | Ahmad Zakir |
| Technology | Python, XML, PostgreSQL, JavaScript |

