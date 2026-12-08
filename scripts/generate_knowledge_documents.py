
from pathlib import Path
import json
import re

import pymupdf
from docx import Document
from docx.shared import Inches, Pt


# ============================================================
# CONFIGURATION
# ============================================================

BASE_DIR = Path(__file__).resolve().parent.parent
RAW_DIR = BASE_DIR / "data" / "raw"

EFFECTIVE_DATE = "2026-12-01"
DOCUMENT_VERSION = "1.0"


# ============================================================
# KNOWLEDGE DOCUMENTS
# ============================================================

DOCUMENTS = [

    # ========================================================
    # HR
    # ========================================================

    {
        "id": "HR-001",
        "title": "Employee Leave Policy",
        "category": "Employee Benefits",
        "department": "Human Resources",
        "folder": "hr",
        "filename": "employee_leave_policy",
        "sections": [
            ("1. Purpose",
             "This policy defines annual leave and sick leave "
             "entitlements at Northstar Technologies."),
            ("2. Annual Leave",
             "Eligible employees receive 24 working days of annual "
             "leave per calendar year. Requests should be submitted "
             "in advance through the designated leave process."),
            ("3. Sick Leave",
             "Employees receive 12 working days of sick leave per "
             "calendar year. Employees should notify their manager "
             "as soon as reasonably possible when illness prevents "
             "them from working."),
            ("4. Leave Approval",
             "Leave requests are subject to manager approval and "
             "business requirements. Employees should not assume "
             "approval until confirmation is received."),
            ("5. Responsibilities",
             "Employees must submit accurate leave requests. Managers "
             "must review requests and maintain appropriate team coverage."),
            ("6. Policy Administration",
             "Human Resources maintains this policy and addresses "
             "questions about employee leave entitlements."),
        ],
    },

    {
        "id": "HR-002",
        "title": "Remote Work Policy",
        "category": "Workplace Policy",
        "department": "Human Resources",
        "folder": "hr",
        "filename": "remote_work_policy",
        "sections": [
            ("1. Purpose",
             "This policy establishes guidelines for remote work "
             "arrangements at Northstar Technologies."),
            ("2. Remote Work Eligibility",
             "Remote work is subject to role requirements, team "
             "requirements, business needs, and manager approval."),
            ("3. Remote Work Allowance",
             "Employees may work remotely for up to three working "
             "days per week with team approval."),
            ("4. Approval Process",
             "Employees must coordinate remote work schedules with "
             "their managers. Managers should consider project "
             "deadlines, collaboration, and operational coverage."),
            ("5. Availability and Communication",
             "Remote employees must remain reachable during agreed "
             "working hours and participate in required meetings."),
            ("6. Information Security",
             "Employees working remotely must protect company "
             "information and use company-approved applications."),
            ("7. Policy Administration",
             "Human Resources administers this policy in coordination "
             "with department managers."),
        ],
    },

    {
        "id": "HR-003",
        "title": "Employee Onboarding Policy",
        "category": "Employee Lifecycle",
        "department": "Human Resources",
        "folder": "hr",
        "filename": "employee_onboarding_policy",
        "sections": [
            ("1. Purpose",
             "This policy defines the employee onboarding process "
             "at Northstar Technologies."),
            ("2. Pre-Joining Activities",
             "Human Resources coordinates employment documentation, "
             "joining information, and communication with the "
             "relevant department."),
            ("3. Employee Registration",
             "New employees must complete required onboarding "
             "documentation through approved company processes."),
            ("4. IT Access and Equipment",
             "IT coordinates approved user accounts, system access, "
             "and required equipment based on employee roles."),
            ("5. Department Orientation",
             "Managers introduce new employees to their teams, "
             "explain role expectations, and coordinate initial work."),
            ("6. Security Awareness",
             "New employees must understand company information "
             "security responsibilities and applicable policies."),
            ("7. Onboarding Responsibilities",
             "Human Resources coordinates onboarding. Managers and "
             "supporting departments complete their assigned activities."),
        ],
    },

    # ========================================================
    # INFORMATION TECHNOLOGY
    # ========================================================

    {
        "id": "IT-001",
        "title": "IT Helpdesk and Ticket Priority Policy",
        "category": "IT Service Management",
        "department": "Information Technology",
        "folder": "it",
        "filename": "it_helpdesk_priority_policy",
        "sections": [
            ("1. Purpose",
             "This policy defines how employees report IT issues "
             "and how support tickets are classified."),
            ("2. Ticket Submission",
             "Employees should report IT problems through the "
             "designated helpdesk process, including a clear issue "
             "description and business impact."),
            ("3. Priority P1 - Critical",
             "P1 represents a critical business-wide outage or "
             "severe disruption affecting essential business operations."),
            ("4. Priority P2 - High",
             "P2 represents a major service disruption affecting "
             "important business functions or multiple users."),
            ("5. Priority P3 - Normal",
             "P3 represents a normal functionality issue affecting "
             "an individual user or limited business function."),
            ("6. Priority P4 - Low",
             "P4 represents a general service request, minor issue, "
             "or non-urgent assistance request."),
            ("7. Ticket Management",
             "IT personnel review tickets, assign priorities, "
             "coordinate resolution, and maintain ticket statuses."),
            ("8. Employee Responsibilities",
             "Employees should provide accurate information, "
             "respond to support requests, and avoid duplicate tickets."),
        ],
    },

    {
        "id": "IT-002",
        "title": "Password and Account Access Policy",
        "category": "Identity and Access Management",
        "department": "Information Technology",
        "folder": "it",
        "filename": "password_account_access_policy",
        "sections": [
            ("1. Purpose",
             "This policy defines employee responsibilities for "
             "protecting passwords and accessing company systems."),
            ("2. Account Ownership",
             "Company accounts are assigned to individual users. "
             "Employees must not share accounts or credentials."),
            ("3. Password Protection",
             "Employees must protect passwords and authentication "
             "credentials from unauthorized disclosure."),
            ("4. Account Access",
             "Access to company systems must be approved according "
             "to employee roles and business responsibilities."),
            ("5. Suspicious Activity",
             "Employees who suspect unauthorized access, credential "
             "exposure, or unusual login activity must report it "
             "immediately through the appropriate IT or Security process."),
            ("6. Access Changes",
             "Changes to employee roles may require updates to "
             "account permissions through the approved IT process."),
            ("7. Responsibilities",
             "Employees protect their credentials. IT and Security "
             "coordinate account administration and access protection."),
        ],
    },

    {
        "id": "IT-003",
        "title": "IT Asset Management Policy",
        "category": "IT Asset Management",
        "department": "Information Technology",
        "folder": "it",
        "filename": "it_asset_management_policy",
        "sections": [
            ("1. Purpose",
             "This policy establishes guidelines for managing "
             "company-owned IT assets."),
            ("2. Asset Registration",
             "Company IT assets must be recorded in asset management "
             "records, including identification, asset type, assigned "
             "employee when applicable, and current status."),
            ("3. Asset Assignment",
             "IT assets may be assigned to employees according "
             "to business requirements and approval procedures."),
            ("4. Employee Responsibilities",
             "Employees must take reasonable care of assigned "
             "equipment and use it for authorized business purposes."),
            ("5. Asset Maintenance",
             "Equipment requiring repair or maintenance should "
             "be reported to IT through the designated support process."),
            ("6. Asset Return",
             "Employees must coordinate asset returns when requested "
             "or when employment or role changes require equipment "
             "to be returned."),
            ("7. Asset Retirement",
             "IT coordinates retirement and appropriate disposal "
             "of company IT assets."),
            ("8. Asset Records",
             "IT maintains asset records and updates assignments "
             "and asset statuses."),
        ],
    },

    # ========================================================
    # SECURITY
    # ========================================================

    {
        "id": "SEC-001",
        "title": "Security Incident Reporting Policy",
        "category": "Incident Management",
        "department": "Security",
        "folder": "security",
        "filename": "security_incident_reporting_policy",
        "sections": [
            ("1. Purpose",
             "This policy establishes the process for identifying, "
             "reporting, and managing security incidents."),
            ("2. Immediate Reporting",
             "Employees must report suspected or confirmed security "
             "incidents immediately through the designated security "
             "reporting channel. Employees must not delay reporting "
             "while attempting to investigate independently."),
            ("3. Examples of Security Incidents",
             "Incidents include phishing attempts, unauthorized "
             "system access, malware infections, suspected data "
             "exposure, credential compromise, insider threats, "
             "and network intrusion."),
            ("4. Incident Information",
             "Reports should include available details such as "
             "the affected system, observed activity, detection "
             "time, and potential business impact."),
            ("5. Investigation",
             "Security coordinates incident investigation, severity "
             "assessment, documentation, and response activities."),
            ("6. Employee Responsibilities",
             "Employees must cooperate with authorized Security "
             "personnel, preserve relevant information, and avoid "
             "sharing incident details with unauthorized individuals."),
            ("7. Incident Closure",
             "Incidents may be resolved or closed after appropriate "
             "investigation and response activities are completed "
             "and documented."),
        ],
    },

    {
        "id": "SEC-002",
        "title": "Phishing and Email Security Policy",
        "category": "Email Security",
        "department": "Security",
        "folder": "security",
        "filename": "phishing_email_security_policy",
        "sections": [
            ("1. Purpose",
             "This policy defines employee responsibilities for "
             "recognizing and reporting suspicious emails."),
            ("2. Recognizing Phishing",
             "Phishing messages may contain suspicious links, "
             "unexpected attachments, requests for credentials, "
             "unusual payment instructions, or artificial urgency."),
            ("3. Handling Suspicious Messages",
             "Employees must not open unexpected attachments, "
             "follow suspicious links, provide credentials, or "
             "respond to suspected malicious messages."),
            ("4. Reporting",
             "Employees must report suspected phishing messages "
             "immediately through the designated security channel."),
            ("5. Credential Exposure",
             "Employees who enter credentials into a suspected "
             "phishing website must immediately report the event "
             "to Security and follow authorized IT and Security "
             "instructions."),
            ("6. Email Attachments",
             "Employees should verify unexpected attachments and "
             "use company-approved systems for business documents."),
            ("7. Awareness",
             "Employees are expected to participate in security "
             "awareness activities and follow published guidance."),
        ],
    },

    {
        "id": "SEC-003",
        "title": "Data Protection and Access Control Policy",
        "category": "Data Security",
        "department": "Security",
        "folder": "security",
        "filename": "data_protection_access_control_policy",
        "sections": [
            ("1. Purpose",
             "This policy establishes internal requirements for "
             "protecting company information and controlling access."),
            ("2. Data Access",
             "Access must be granted according to employee "
             "responsibilities and approved business requirements."),
            ("3. Role-Based Access",
             "Northstar Technologies follows role-based access "
             "principles. Employees should receive only the "
             "permissions required for their assigned duties."),
            ("4. Data Handling",
             "Employees must use company-approved applications "
             "and storage locations when handling company information."),
            ("5. Data Sharing",
             "Company information must not be shared with unauthorized "
             "individuals. Employees must verify recipient authorization "
             "before sharing business data."),
            ("6. Access Review",
             "Access permissions should be reviewed when employees "
             "change roles, responsibilities, or employment status. "
             "Unnecessary access must be removed through the IT process."),
            ("7. Suspected Data Exposure",
             "Suspected unauthorized disclosure, loss, or exposure "
             "of company information must be reported immediately "
             "to Security."),
            ("8. Responsibilities",
             "Employees protect information they access. IT and "
             "Security coordinate access controls and investigate "
             "suspected data security incidents."),
        ],
    },

    # ========================================================
    # FINANCE
    # ========================================================

    {
        "id": "FIN-001",
        "title": "Procurement and Purchase Approval Policy",
        "category": "Procurement",
        "department": "Finance",
        "folder": "finance",
        "filename": "procurement_purchase_approval_policy",
        "sections": [
            ("1. Purpose",
             "This policy defines the procurement request and "
             "purchase approval process at Northstar Technologies."),

            ("2. Purchase Requests",
             "Employees must submit purchase requests through "
             "the designated company procurement process. Requests "
             "should include the business purpose, description, "
             "requested amount, and relevant department information."),

            ("3. Manager Approval",
             "Purchase requests up to and including USD 5,000 "
             "require manager approval."),

            ("4. Finance Approval",
             "Purchase requests above USD 5,000 require manager "
             "approval and additional Finance approval."),

            ("5. Approval Responsibilities",
             "Managers review business need and departmental "
             "requirements. Finance reviews purchases that exceed "
             "the defined approval threshold."),

            ("6. Approval Records",
             "Purchase requests and approval decisions must be "
             "recorded in the company's procurement records. "
             "Approval records should identify the purchase order, "
             "approver, approval level, and decision."),

            ("7. Rejected Requests",
             "Rejected purchase requests must not proceed as "
             "approved purchases. Employees may submit a revised "
             "request through the appropriate process."),

            ("8. Policy Administration",
             "Finance is responsible for maintaining procurement "
             "approval guidance and addressing questions about "
             "purchase approval requirements."),
        ],
    },

    {
        "id": "FIN-002",
        "title": "Employee Expense Reimbursement Policy",
        "category": "Expense Management",
        "department": "Finance",
        "folder": "finance",
        "filename": "employee_expense_reimbursement_policy",
        "sections": [
            ("1. Purpose",
             "This policy defines the process for submitting and "
             "reviewing eligible employee business expenses."),

            ("2. Eligible Business Expenses",
             "Expenses must be incurred for legitimate business "
             "purposes and must be consistent with company "
             "requirements and the employee's work responsibilities."),

            ("3. Expense Submission",
             "Employees must submit expense claims through the "
             "designated company expense process. Claims should "
             "include the expense date, amount, business purpose, "
             "and relevant supporting documentation."),

            ("4. Supporting Documentation",
             "Employees should provide receipts or other available "
             "supporting records required to review the expense."),

            ("5. Manager Review",
             "The employee's manager reviews submitted expenses "
             "for business purpose and departmental relevance."),

            ("6. Finance Review",
             "Finance reviews expense claims for completeness, "
             "supporting documentation, and consistency with "
             "company expense requirements."),

            ("7. Rejected Claims",
             "Claims that are incomplete, unsupported, or "
             "inconsistent with company requirements may be "
             "returned or rejected for clarification."),

            ("8. Employee Responsibilities",
             "Employees must submit accurate claims and must not "
             "submit duplicate or misleading expense information."),

            ("9. Policy Administration",
             "Finance maintains this policy and coordinates "
             "expense reimbursement administration."),
        ],
    },

    {
        "id": "FIN-003",
        "title": "Vendor Management Policy",
        "category": "Vendor Management",
        "department": "Finance",
        "folder": "finance",
        "filename": "vendor_management_policy",
        "sections": [
            ("1. Purpose",
             "This policy defines internal requirements for "
             "managing vendors and maintaining procurement records."),

            ("2. Vendor Registration",
             "Vendors must be recorded in the company's designated "
             "vendor management records before being used for "
             "approved procurement activities."),

            ("3. Vendor Information",
             "Vendor records should contain relevant identification "
             "and contact information required for business "
             "and procurement administration."),

            ("4. Vendor Selection",
             "Departments should consider business requirements, "
             "service suitability, cost, and relevant vendor "
             "information when requesting purchases."),

            ("5. Purchase Documentation",
             "Purchases involving vendors must be supported by "
             "appropriate purchase request and approval records."),

            ("6. Vendor Performance",
             "Departments may review vendor service quality, "
             "delivery performance, and business suitability "
             "when evaluating ongoing vendor relationships."),

            ("7. Vendor Record Maintenance",
             "Relevant vendor information should be maintained "
             "and updated when changes are identified."),

            ("8. Responsibilities",
             "Finance coordinates procurement record requirements. "
             "Requesting departments provide relevant business "
             "information and participate in vendor reviews."),
        ],
    },

    # ========================================================
    # CUSTOMER SUCCESS
    # ========================================================

    {
        "id": "CS-001",
        "title": "Support Case Management and SLA Policy",
        "category": "Customer Support Operations",
        "department": "Customer Success",
        "folder": "customer_success",
        "filename": "support_case_management_sla_policy",
        "sections": [
            ("1. Purpose",
             "This policy defines how Northstar Technologies records, "
             "prioritizes, assigns, and resolves customer support cases."),
            ("2. Case Registration",
             "Customer issues and requests must be recorded through "
             "the designated support process. Case records should include "
             "the customer reference, affected product, issue description, "
             "priority, status, and relevant timestamps."),
            ("3. Case Priorities",
             "Critical cases represent severe customer-impacting issues "
             "requiring urgent attention. High cases represent significant "
             "service or business impact. Medium cases represent standard "
             "product or service issues. Low cases represent general "
             "questions or requests with limited impact."),
            ("4. Service Level Targets",
             "The internal support targets are 4 hours for Critical cases, "
             "8 hours for High cases, 24 hours for Medium cases, and "
             "72 hours for Low cases. These values are recorded in hours "
             "and are used to guide support handling and monitoring."),
            ("5. Assignment and Ownership",
             "Each case should have an assigned Customer Success owner. "
             "The assigned owner is responsible for reviewing the issue, "
             "communicating with the customer, coordinating investigation, "
             "and keeping the case record current."),
            ("6. Case Status",
             "Case statuses must accurately reflect the current handling "
             "stage, such as Open, In Progress, Resolved, or Closed. "
             "A case should be marked Resolved only after the resolution "
             "has been recorded."),
            ("7. Customer Communication",
             "Customer Success personnel should provide clear, accurate, "
             "and timely updates. Communications must not promise an "
             "unconfirmed resolution or commitment."),
            ("8. Resolution and Closure",
             "Resolution details should be recorded in the case. Cases "
             "may be closed after the resolution and required follow-up "
             "activities have been documented."),
            ("9. Responsibilities",
             "Customer Success manages case ownership and customer "
             "communication. Relevant technical teams assist with "
             "investigation and resolution when required.")
        ],
    },

    {
        "id": "CS-002",
        "title": "Customer Escalation Policy",
        "category": "Customer Escalation Management",
        "department": "Customer Success",
        "folder": "customer_success",
        "filename": "customer_escalation_policy",
        "sections": [
            ("1. Purpose",
             "This policy defines how customer issues are escalated "
             "when they require additional attention, expertise, or "
             "management involvement."),
            ("2. Reasons for Escalation",
             "A case may require escalation when it has critical "
             "customer impact, significant business impact, a risk "
             "of missing its service level target, repeated unsuccessful "
             "resolution attempts, or requires authority beyond the "
             "assigned case owner."),
            ("3. Priority-Based Escalation",
             "Critical cases must receive urgent attention and be "
             "raised promptly with the appropriate Customer Success "
             "lead and technical response team. High-impact cases "
             "should be escalated when additional resources or "
             "coordination are required."),
            ("4. Escalation Information",
             "The escalation record should include the case reference, "
             "customer, product, issue summary, priority, business impact, "
             "actions already taken, current status, and assistance required."),
            ("5. Escalation Ownership",
             "The assigned case owner remains responsible for customer "
             "communication unless ownership is explicitly transferred. "
             "The receiving team or escalation owner must coordinate "
             "the next actions and keep the case record updated."),
            ("6. Cross-Functional Coordination",
             "Customer Success may involve Engineering, IT, Security, "
             "or other relevant departments according to the nature "
             "of the issue. Information shared during escalation must "
             "be limited to what is required to investigate and resolve "
             "the customer issue."),
            ("7. Customer Communication",
             "Customers should receive appropriate status updates "
             "through the approved communication process. Employees "
             "must communicate confirmed facts and avoid unsupported "
             "promises about resolution times."),
            ("8. Escalation Closure",
             "The escalation may be closed after the issue, actions, "
             "decisions, and customer communication have been documented "
             "and the case has returned to the appropriate handling process."),
            ("9. Responsibilities",
             "Customer Success coordinates customer escalations. "
             "Department leads and technical teams provide the required "
             "expertise and support.")
        ],
    },

    {
        "id": "CS-003",
        "title": "Customer Data Handling Policy",
        "category": "Customer Data Protection",
        "department": "Customer Success",
        "folder": "customer_success",
        "filename": "customer_data_handling_policy",
        "sections": [
            ("1. Purpose",
             "This policy establishes internal requirements for "
             "accessing, using, storing, and sharing customer information "
             "during customer support and account activities."),
            ("2. Authorized Access",
             "Employees may access customer information only when "
             "required for their assigned responsibilities and "
             "authorized business purposes. Access must follow the "
             "company's role-based access principles."),
            ("3. Minimum Necessary Use",
             "Employees should access and use only the customer "
             "information necessary to perform the task. Customer "
             "information must not be browsed, collected, or reused "
             "for unrelated purposes."),
            ("4. Approved Systems",
             "Customer information must be handled through company-approved "
             "applications and storage locations. Employees must not "
             "transfer customer information to personal accounts, "
             "unapproved services, or unauthorized storage locations."),
            ("5. Customer Information Sharing",
             "Before sharing customer information, employees must verify "
             "that the recipient is authorized and that the information "
             "is required for the stated business purpose. Information "
             "must not be disclosed to unauthorized individuals."),
            ("6. Support Case Records",
             "Customer Success personnel should record only relevant "
             "information needed to understand, investigate, and resolve "
             "a support case. Case notes and attachments must be handled "
             "using approved company processes."),
            ("7. Suspected Data Exposure",
             "Any suspected loss, unauthorized access, disclosure, "
             "or exposure of customer information must be reported "
             "immediately through the designated Security reporting "
             "process. Employees must not delay reporting while "
             "attempting to investigate independently."),
            ("8. Access Changes",
             "When an employee changes role or no longer requires "
             "customer data access, the relevant access permissions "
             "should be reviewed and updated through the approved IT process."),
            ("9. Responsibilities",
             "Customer Success employees are responsible for handling "
             "customer information appropriately. IT and Security "
             "coordinate access controls and investigate suspected "
             "data security incidents.")
        ],
    },

]


# ============================================================
# DOCUMENT METADATA AND TEXT
# ============================================================

def build_metadata(document):
    return {
        **document,
        "version": DOCUMENT_VERSION,
        "effective_date": EFFECTIVE_DATE,
        "document_type": "Internal Company Policy",
    }


def build_document_text(metadata):
    lines = [
        metadata["title"],
        "",
        f"Document ID: {metadata['id']}",
        f"Department: {metadata['department']}",
        f"Category: {metadata['category']}",
        f"Version: {metadata['version']}",
        f"Effective Date: {metadata['effective_date']}",
        f"Document Type: {metadata['document_type']}",
        "",
        "Northstar Technologies",
        "",
    ]

    for heading, content in metadata["sections"]:
        lines.extend([heading, content, ""])

    lines.extend([
        "Document Control",
        "This is a fictional internal policy document created "
        "for the Northstar Technologies enterprise knowledge "
        "assistant project.",
        f"Document ID: {metadata['id']}",
        f"Responsible Department: {metadata['department']}",
        "For questions, contact the responsible department "
        "through the company's designated internal process.",
    ])

    return "\n".join(lines)


# ============================================================
# DOCX GENERATION
# ============================================================

def generate_docx(metadata, output_path):
    doc = Document()

    for section in doc.sections:
        section.top_margin = Inches(0.75)
        section.bottom_margin = Inches(0.75)
        section.left_margin = Inches(0.85)
        section.right_margin = Inches(0.85)

    doc.styles["Normal"].font.name = "Arial"
    doc.styles["Normal"].font.size = Pt(10)

    heading = doc.add_heading("NORTHSTAR TECHNOLOGIES", level=1)
    heading.alignment = 1

    subtitle = doc.add_paragraph("Internal Knowledge Base")
    subtitle.alignment = 1

    title = doc.add_heading(metadata["title"], level=0)
    title.alignment = 1

    table = doc.add_table(rows=0, cols=2)
    table.style = "Table Grid"

    metadata_rows = [
        ("Document ID", metadata["id"]),
        ("Department", metadata["department"]),
        ("Category", metadata["category"]),
        ("Version", metadata["version"]),
        ("Effective Date", metadata["effective_date"]),
        ("Document Type", metadata["document_type"]),
    ]

    for key, value in metadata_rows:
        cells = table.add_row().cells
        cells[0].text = key
        cells[1].text = value

        for run in cells[0].paragraphs[0].runs:
            run.bold = True

    for section_heading, content in metadata["sections"]:
        doc.add_heading(section_heading, level=2)
        doc.add_paragraph(content)

    doc.add_heading("Document Control", level=2)

    doc.add_paragraph(
        "This is a fictional internal policy document created "
        "for the Northstar Technologies enterprise knowledge "
        "assistant project."
    )

    doc.add_paragraph(f"Document ID: {metadata['id']}")
    doc.add_paragraph(
        f"Responsible Department: {metadata['department']}"
    )

    doc.add_paragraph(
        "For questions, contact the responsible department "
        "through the company's designated internal process."
    )

    for section in doc.sections:
        footer = section.footer.paragraphs[0]
        footer.text = (
            f"Northstar Technologies | {metadata['id']} "
            f"| Version {metadata['version']}"
        )
        footer.alignment = 1

    doc.save(output_path)


# ============================================================
# PDF GENERATION
# ============================================================

def wrap_text(text, font_name, font_size, max_width):
    words = text.split()
    lines = []
    current = ""

    for word in words:
        candidate = f"{current} {word}".strip()

        width = pymupdf.get_text_length(
            candidate,
            fontname=font_name,
            fontsize=font_size,
        )

        if width <= max_width:
            current = candidate
        else:
            if current:
                lines.append(current)

            current = word

    if current:
        lines.append(current)

    return lines


def generate_pdf(metadata, output_path):
    pdf = pymupdf.open()

    page_width = 595
    page_height = 842

    left = 55
    right = 55
    top = 65
    bottom = 65

    content_width = page_width - left - right

    regular_font = "helv"
    bold_font = "hebo"

    page = None
    y = top

    def add_page():
        nonlocal page, y

        page = pdf.new_page(
            width=page_width,
            height=page_height,
        )

        y = top

        page.insert_text(
            (left, 35),
            "NORTHSTAR TECHNOLOGIES",
            fontname=bold_font,
            fontsize=10,
            color=(0.15, 0.25, 0.40),
        )

        page.draw_line(
            (left, 45),
            (page_width - right, 45),
            color=(0.65, 0.65, 0.65),
            width=0.7,
        )

    def write_text(
        text,
        fontsize=10,
        bold=False,
        spacing=15,
        color=(0, 0, 0),
    ):
        nonlocal y, page

        font = bold_font if bold else regular_font

        for line in wrap_text(
            text,
            font,
            fontsize,
            content_width,
        ):
            if y > page_height - bottom:
                add_page()

            page.insert_text(
                (left, y),
                line,
                fontname=font,
                fontsize=fontsize,
                color=color,
            )

            y += spacing

    add_page()

    write_text(
        metadata["title"],
        fontsize=19,
        bold=True,
        spacing=27,
        color=(0.12, 0.20, 0.35),
    )

    y += 8

    metadata_lines = [
        f"Document ID: {metadata['id']}",
        f"Department: {metadata['department']}",
        f"Category: {metadata['category']}",
        f"Version: {metadata['version']}",
        f"Effective Date: {metadata['effective_date']}",
        f"Document Type: {metadata['document_type']}",
    ]

    for line in metadata_lines:
        write_text(line, fontsize=9, spacing=14)

    y += 12

    for heading, content in metadata["sections"]:
        y += 8

        write_text(
            heading,
            fontsize=12,
            bold=True,
            spacing=18,
            color=(0.12, 0.25, 0.42),
        )

        y += 2

        write_text(
            content,
            fontsize=10,
            spacing=15,
        )

    y += 12

    write_text(
        "Document Control",
        fontsize=12,
        bold=True,
        spacing=18,
        color=(0.12, 0.25, 0.42),
    )

    write_text(
        "This is a fictional internal policy document created "
        "for the Northstar Technologies enterprise knowledge "
        "assistant project.",
        fontsize=9,
        spacing=14,
    )

    write_text(
        f"Document ID: {metadata['id']}",
        fontsize=9,
        spacing=14,
    )

    write_text(
        f"Responsible Department: {metadata['department']}",
        fontsize=9,
        spacing=14,
    )

    write_text(
        "For questions, contact the responsible department "
        "through the company's designated internal process.",
        fontsize=9,
        spacing=14,
    )

    for number, current_page in enumerate(pdf, start=1):
        footer = (
            f"Northstar Technologies | {metadata['id']} "
            f"| Version {metadata['version']} | Page {number}"
        )

        current_page.insert_text(
            (left, page_height - 30),
            footer,
            fontname=regular_font,
            fontsize=8,
            color=(0.4, 0.4, 0.4),
        )

    pdf.save(output_path)
    pdf.close()


# ============================================================
# VALIDATION
# ============================================================

def validate_document(document):
    required = [
        "id",
        "title",
        "category",
        "department",
        "folder",
        "filename",
        "sections",
    ]

    for field in required:
        if field not in document:
            raise ValueError(
                f"Missing field {field} in "
                f"{document.get('id', 'UNKNOWN')}"
            )

    if not re.fullmatch(r"[A-Z]+-\d{3}", document["id"]):
        raise ValueError(
            f"Invalid document ID: {document['id']}"
        )

    if not document["sections"]:
        raise ValueError(
            f"No sections found in {document['id']}"
        )


# ============================================================
# GENERATE ALL DOCUMENTS AND MANIFEST
# ============================================================

def generate_all_documents():
    seen_ids = set()
    manifest = []
    generated_files = 0

    print("\nStarting knowledge document generation...\n")

    for document in DOCUMENTS:

        validate_document(document)

        if document["id"] in seen_ids:
            raise ValueError(
                f"Duplicate document ID: {document['id']}"
            )

        seen_ids.add(document["id"])

        metadata = build_metadata(document)

        output_dir = RAW_DIR / document["folder"]
        output_dir.mkdir(parents=True, exist_ok=True)

        pdf_path = output_dir / f"{document['filename']}.pdf"
        docx_path = output_dir / f"{document['filename']}.docx"

        generate_pdf(metadata, pdf_path)
        generate_docx(metadata, docx_path)

        generated_files += 2

        manifest.append({
            "document_id": metadata["id"],
            "title": metadata["title"],
            "department": metadata["department"],
            "category": metadata["category"],
            "version": metadata["version"],
            "effective_date": metadata["effective_date"],
            "document_type": metadata["document_type"],
            "folder": metadata["folder"],
            "filename": metadata["filename"],
            "formats": ["pdf", "docx"],
        })

        print(
            f"Generated {metadata['id']}: "
            f"{metadata['title']} -> {metadata['folder']}"
        )

    manifest_path = RAW_DIR / "document_manifest.json"

    with open(
        manifest_path,
        "w",
        encoding="utf-8",
    ) as file:
        json.dump(
            manifest,
            file,
            indent=4,
            ensure_ascii=False,
        )

    print("\nKnowledge document generation completed.")
    print(f"Policies generated: {len(DOCUMENTS)}")
    print(f"Files generated: {generated_files}")
    print(
        "Manifest generated: "
        f"{manifest_path.relative_to(BASE_DIR)}"
    )


if __name__ == "__main__":
    generate_all_documents()
