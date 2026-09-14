# CARDIEX ❤️
### AI-Assisted Cardiac Health Monitoring, Risk Screening & Family Support Platform

Cardiex is a full-stack healthcare-support application designed to help users organize cardiac-health information, monitor personal health metrics, understand potential risk factors, review symptoms, manage medications, process medical reports, and access family-centered health support.

> **Medical Safety Notice:** Cardiex is an assistive software prototype. It is not a doctor, emergency service, diagnostic device, or replacement for qualified medical care. Risk scores and AI-generated explanations must not be treated as definitive medical advice. In an emergency, contact the appropriate local emergency service immediately.

---

## 📌 Table of Contents

- [Overview](#-overview)
- [Problem Statement](#-problem-statement)
- [Objectives](#-objectives)
- [Core Features](#-core-features)
- [How Cardiex Works](#-how-cardiex-works)
- [Technology Stack](#-technology-stack)
- [Project Structure](#-project-structure)
- [System Architecture](#-system-architecture)
- [Prerequisites](#-prerequisites)
- [Installation and Setup](#-installation-and-setup)
- [Environment Variables](#-environment-variables)
- [Using the Application](#-using-the-application)
- [API Documentation](#-api-documentation)
- [Testing](#-testing)
- [Security Considerations](#-security-considerations)
- [Medical Safety](#-medical-safety)
- [Deployment Checklist](#-deployment-checklist)
- [Known Limitations](#-known-limitations)
- [Future Enhancements](#-future-enhancements)
- [Contributing](#-contributing)
- [Contributors](#-contributors)
- [License](#-license)

---

## 🔎 Overview

Cardiex brings several cardiac-health support capabilities into one application.

The platform is designed to provide:

- Personal health-profile management
- Rule-based cardiac-risk screening
- Symptom review and triage support
- Health-metric tracking
- Medication organization
- AI-powered health conversations
- Medical-report and OCR assistance
- Health analytics and trends
- Family-profile support
- Emergency-support interfaces
- Hospital-map functionality

Cardiex combines a modern web frontend with a Python-based backend and AI-related services.

The repository contains a primary frontend/backend implementation and an additional nested `CARDIEX` implementation containing an agent-oriented AI architecture. Before deployment, the team should select and maintain one canonical implementation.

---

## ❗ Problem Statement

Cardiac-health information is often scattered across medical reports, notebooks, healthcare applications, and informal conversations.

Users may find it difficult to:

1. Maintain a consistent record of their health information.
2. Understand how multiple risk factors relate to one another.
3. Track symptoms and health measurements over time.
4. Organize medication information.
5. Interpret medical reports in simple language.
6. Involve trusted family members or caregivers.
7. Recognize when symptoms may require urgent professional attention.

Cardiex aims to provide a centralized, explainable, and user-friendly health-support experience while keeping clinical decisions with qualified healthcare professionals.

---

## 🎯 Objectives

- Centralize personal cardiac-health information.
- Provide explainable, rule-based risk screening.
- Help users record and review symptoms.
- Present health measurements through dashboards and charts.
- Support medication organization and reminders.
- Offer AI-assisted explanations using medical knowledge sources.
- Provide medical-report processing and OCR assistance.
- Enable family-oriented health support with authorization.
- Present emergency guidance clearly and responsibly.
- Build a modular architecture that can be extended and tested.

---

## ✨ Core Features

### 1. 🔐 Authentication

- User registration
- User login
- Password hashing
- JWT-based authentication
- Protected API routes

### 2. ❤️ Health Profile

Users can maintain health information such as:

- Age
- Blood pressure
- Cholesterol
- Diabetes status
- Smoking status
- Family history
- Physical-activity information
- Other health details supported by the active schema

### 3. 📊 Cardiac Risk Screening

Cardiex includes a rule-based scoring engine that considers selected health factors and produces:

- A calculated score
- A risk category or level
- Explanatory information
- Suggested next steps

The score is intended for prototype screening and education. It is not a clinically validated probability of heart attack, stroke, or cardiovascular death.

### 4. 🩺 Symptom Checker and Triage Support

The symptom functionality is intended to:

- Record symptoms
- Review symptom information
- Identify potentially concerning patterns
- Provide escalation guidance
- Encourage professional medical evaluation

Emergency rules should take priority over conversational AI responses.

### 5. 📈 Health Metrics

The application includes functionality for recording and visualizing health measurements, such as:

- Blood pressure
- Heart rate
- Weight
- Other supported health metrics

Metrics should be stored with appropriate units and timestamps wherever possible.

### 6. 🤖 AI Health Assistant

The AI layer can support:

- General health education
- Explanation of medical terminology
- Health-information summarization
- Cardiac-health questions
- Medical-report explanations
- Guidance based on retrieved knowledge

AI output must be treated as informational and reviewed critically.

### 7. 📄 Medical Reports and OCR

The project contains OCR and report-processing components intended to:

- Extract text from uploaded reports
- Identify relevant values
- Detect possible anomalies
- Explain report content in accessible language

OCR and AI extraction can make mistakes. Important values must be checked against the original document and discussed with a qualified healthcare professional.

### 8. 💊 Medication Management

The medication module is intended to support:

- Medication names
- Dosage information
- Frequency
- Intake or reminder times
- Medication organization

Cardiex must not independently alter prescriptions or recommend medication changes.

### 9. 👨‍👩‍👧 Family Support

Family-related functionality is intended to support:

- Family profiles
- Authorized profile access
- Family health information
- Caregiver-oriented monitoring

Access to another person's health data must require explicit authorization and must be enforced on the server.

### 10. 📉 Analytics

The analytics interface can present:

- Health trends
- Historical measurements
- Risk information
- Summary statistics
- Visual charts

### 11. 🚨 Emergency Support

The project includes emergency-mode and hospital-map components intended to provide:

- Prominent emergency guidance
- Emergency-related information
- Hospital-location support
- Location-based assistance where permission is available

The application must not claim to dispatch emergency services unless a real, verified integration exists.

---

## 🔄 How Cardiex Works

A typical user journey is:

```text
Register / Login
       │
       ▼
Create Health Profile
       │
       ▼
Record Health Metrics
       │
       ▼
Run Cardiac Risk Screening
       │
       ▼
Review Symptoms / Reports
       │
       ▼
Receive Explainable Information
       │
       ▼
Track Trends and Medications
       │
       ▼
Use Authorized Family Support
       │
       ▼
Seek Professional Care When Required
```

### AI-Assisted Medical-Report Workflow

```text
Medical Report Upload
        │
        ▼
OCR / Text Extraction
        │
        ▼
Structured Information Extraction
        │
        ▼
Anomaly or Pattern Identification
        │
        ▼
Medical Knowledge Retrieval
        │
        ▼
AI Explanation
        │
        ▼
User Review + Professional Confirmation
```

---

## 🧰 Technology Stack

### Frontend

| Technology | Purpose |
|---|---|
| React 19 | User interface |
| TypeScript | Type-safe development |
| Vite | Development and build tool |
| React Router | Navigation |
| Axios | API communication |
| Tailwind CSS | Styling |
| Framer Motion | Animations |
| Lucide React | Icons |
| Recharts | Data visualization |
| React Markdown | Markdown rendering |
| Google Maps API library | Map and hospital functionality |

### Backend

| Technology | Purpose |
|---|---|
| Python | Backend programming language |
| FastAPI | REST API framework |
| Uvicorn | ASGI server |
| SQLAlchemy | Database ORM |
| Pydantic | Data validation |
| SQLite | Local development database |
| PostgreSQL | Production database option |
| Python-JOSE | JWT authentication |
| Passlib / bcrypt | Password hashing |
| python-multipart | File and form handling |
| email-validator | Email validation |

### AI and Intelligence Components

The repository contains components related to:

- Retrieval-Augmented Generation
- Medical knowledge retrieval
- Embeddings
- OCR processing
- Anomaly analysis
- Risk analysis
- Symptom triage
- LLM interaction
- Agent orchestration

---

## 🗂 Project Structure

The main repository is organized approximately as follows:

```text
cardiex-main/
│
├── cardiex-frontend/
│   ├── src/
│   │   ├── components/
│   │   ├── pages/
│   │   └── services/
│   ├── package.json
│   ├── vite.config.ts
│   └── README.md
│
├── cardiex-backend/
│   ├── main.py
│   ├── database.py
│   ├── models.py
│   ├── schemas.py
│   ├── auth.py
│   ├── risk_engine.py
│   ├── symptom_engine.py
│   ├── routers/
│   ├── ai/
│   ├── requirements.txt
│   ├── test.py
│   ├── test_ai.py
│   ├── test_bcrypt.py
│   └── test_payloads.json
│
├── cardiex-backend/CARDIEX/
│   ├── main.py
│   ├── database.py
│   ├── models.py
│   ├── schemas.py
│   ├── auth.py
│   ├── risk_engine.py
│   ├── agents/
│   ├── orchestrator/
│   ├── routers/
│   ├── src/
│   ├── package.json
│   └── requirements.txt
│
└── cardiex.code-workspace
```

> **Important:** The nested `cardiex-backend/CARDIEX` directory appears to contain another application implementation. Confirm which implementation is active before running or deploying the project.

---

## 🏗 System Architecture

```text
┌─────────────────────────────────────┐
│             FRONTEND                │
│       React + TypeScript + Vite     │
│                                     │
│ Dashboard | Metrics | Reports       │
│ AI Chat   | Family  | Alerts        │
└──────────────────┬──────────────────┘
                   │
                   │ HTTP / JSON
                   ▼
┌─────────────────────────────────────┐
│             BACKEND                 │
│              FastAPI                │
│                                     │
│ Authentication                      │
│ Health Profiles                     │
│ Risk Screening                      │
│ Symptoms                            │
│ Metrics                             │
│ Medications                         │
│ Reports                             │
│ Family Access                       │
│ AI / Intelligence                   │
└───────────────┬─────────┬───────────┘
                │         │
                ▼         ▼
       ┌────────────┐ ┌────────────────┐
       │  DATABASE  │ │ AI / RAG LAYER │
       │ SQLAlchemy │ │ LLM + Retrieval│
       │ SQLite /   │ │ OCR + Agents   │
       │ PostgreSQL │ └────────────────┘
       └────────────┘
```

### Recommended Production Architecture

```text
Frontend
   │
   ▼
API Layer
   │
   ▼
Authentication + Authorization
   │
   ▼
Application Services
   ├── Health Service
   ├── Risk Service
   ├── Symptom Service
   ├── Medication Service
   ├── Report Service
   └── Family Service
   │
   ├── PostgreSQL
   ├── AI / RAG Service
   └── Secure File Storage
```

---

## 💻 Prerequisites

Install the following before setting up Cardiex:

- Python 3.10 or newer
- Node.js 18 or newer
- npm
- Git
- SQLite for local development or PostgreSQL for production
- Required API credentials for AI, maps, or other integrations

Verify the installations:

```bash
python --version
node --version
npm --version
git --version
```

On some systems, use `python3` instead of `python`.

---

## 🚀 Installation and Setup

### 1. Clone the Repository

```bash
git clone <YOUR_REPOSITORY_URL>
cd cardiex-main
```

If the project has already been downloaded as a ZIP, extract it and open a terminal in the extracted `cardiex-main` directory.

---

### 2. Configure the Backend

Open a terminal and navigate to the backend:

```bash
cd cardiex-backend
```

Create a virtual environment.

#### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

#### macOS / Linux

```bash
python3 -m venv venv
source venv/bin/activate
```

Install the dependencies:

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

Start the backend:

```bash
uvicorn main:app --reload
```

The backend should be available at:

```text
http://127.0.0.1:8000
```

Backend documentation:

```text
Swagger UI:
http://127.0.0.1:8000/docs

ReDoc:
http://127.0.0.1:8000/redoc
```

> If the team selects the nested `cardiex-backend/CARDIEX` implementation, enter that directory first and follow its corresponding dependency and entry-point configuration.

---

### 3. Configure the Frontend

Open a second terminal and navigate to the frontend:

```bash
cd cardiex-main/cardiex-frontend
```

Install frontend dependencies:

```bash
npm install
```

Create an environment file if required:

#### Windows

```bash
copy .env.example .env
```

#### macOS / Linux

```bash
cp .env.example .env
```

If `.env.example` does not exist, create `.env` manually using the variables listed in the environment-variable section.

---

### 4. Start the Frontend

```bash
npm run dev
```

Vite will display the local development URL, usually:

```text
http://localhost:5173
```

Open the URL shown in the terminal.

---

### 5. Run Both Services

#### Terminal 1 — Backend

```bash
cd cardiex-main/cardiex-backend
venv\Scripts\activate
uvicorn main:app --reload
```

#### Terminal 2 — Frontend

```bash
cd cardiex-main/cardiex-frontend
npm run dev
```

The frontend communicates with the backend through the configured API base URL.

---

## 🔐 Environment Variables

Do not commit secrets to Git.

### Frontend `.env`

```env
VITE_API_BASE_URL=http://localhost:8000
VITE_GOOGLE_MAPS_API_KEY=your_google_maps_api_key
```

### Backend `.env`

```env
DATABASE_URL=sqlite:///./cardiex.db
CARDIEX_SECRET_KEY=replace_with_a_long_random_secret
ACCESS_TOKEN_EXPIRE_MINUTES=30
CORS_ORIGINS=http://localhost:5173
```

Depending on the selected AI implementation, additional variables may be required:

```env
LLM_API_KEY=your_llm_api_key
EMBEDDING_API_KEY=your_embedding_api_key
```

> Use the exact variable names required by the active backend implementation.

### Secret-Management Rules

- Never commit `.env` files.
- Never hardcode JWT secrets.
- Never expose private API keys in frontend code.
- Restrict Google Maps API keys by application and API.
- Use separate development and production credentials.
- Rotate compromised secrets immediately.

---

## 🧭 Using the Application

A recommended demonstration flow is:

1. Open the frontend.
2. Register a new account.
3. Log in.
4. Create or update the health profile.
5. Enter supported health information.
6. Run the cardiac-risk screening.
7. Review the score and explanation.
8. Record health metrics.
9. Open analytics to review trends.
10. Add medication information.
11. Test the symptom checker using non-emergency sample data.
12. Test the AI assistant with general health-education questions.
13. Upload a sample medical report if report processing is configured.
14. Test family functionality using authorized test accounts.
15. Review emergency-mode behavior without treating it as a substitute for emergency services.

---

## 📚 API Documentation

When the backend is running, FastAPI automatically provides interactive API documentation.

### Documentation URLs

```text
Swagger UI:
http://127.0.0.1:8000/docs

ReDoc:
http://127.0.0.1:8000/redoc
```

The repository contains routers for areas such as:

- Authentication
- Health profiles
- Dashboard data
- Risk screening
- Symptoms
- Daily health information
- Metrics
- Medications
- Reports
- Family support
- AI and intelligence
- Emergency support

> Endpoint names and request schemas may differ between the primary implementation and the nested `CARDIEX` implementation. Use the Swagger documentation of the selected backend as the authoritative reference.

### Typical API Flow

```text
POST /auth/register
        │
        ▼
POST /auth/login
        │
        ▼
Receive access token
        │
        ▼
Authorize protected requests
        │
        ▼
Create health profile
        │
        ▼
Calculate risk / record metrics / use features
```

---

## 🧪 Testing

### Backend Tests

From the backend directory:

```bash
pytest
```

If the project uses standalone test files, run them individually as required:

```bash
python test.py
python test_ai.py
python test_bcrypt.py
```

Some test files may require additional configuration, running services, or test data.

### Frontend Checks

From the frontend directory:

```bash
npm run lint
npm run build
```

Preview a production build:

```bash
npm run preview
```

### Recommended Additional Tests

The project should include tests for:

- Registration and login
- Invalid credentials
- Token expiration
- Unauthorized profile access
- Family-data isolation
- Health-data validation
- Risk-score thresholds
- Emergency symptom cases
- Report-upload security
- AI timeout and failure handling
- Database constraints
- Frontend API error states
- Mobile responsiveness
- Accessibility

---

## 🛡 Security Considerations

Cardiex processes sensitive health-related information. Security must be treated as a core requirement.

### Authentication

- Use strong, randomly generated signing secrets.
- Prefer secure, short-lived tokens.
- Consider HttpOnly, Secure, and SameSite cookies.
- Implement refresh-token rotation if refresh tokens are used.
- Rate-limit login and authentication endpoints.
- Do not expose raw authentication errors.

### Authorization

- Enforce access control on every protected endpoint.
- Verify ownership of health profiles server-side.
- Require explicit consent for family access.
- Prevent insecure direct object references.
- Test access between separate users and families.

### Data Protection

- Use HTTPS in production.
- Encrypt sensitive data at rest where appropriate.
- Secure uploaded medical files.
- Restrict file types and file sizes.
- Scan uploads where appropriate.
- Avoid logging medical information or tokens.
- Implement audit logging for sensitive access.
- Establish data-retention and deletion procedures.

### Application Security

- Validate all user input.
- Use parameterized database operations through the ORM.
- Configure CORS with an explicit allowlist.
- Add rate limiting.
- Add security headers.
- Keep dependencies updated.
- Run dependency and secret scans.
- Separate development and production configuration.

---

## 🩺 Medical Safety

Cardiex is a software-support prototype and must not be represented as a clinically validated diagnostic system without appropriate evidence.

### Risk Scoring

- Clearly label the score as screening or educational.
- Explain the factors used.
- Display the date and source of the calculation.
- Avoid presenting custom scores as established clinical risk percentages.
- Validate all thresholds and boundary conditions.

### Symptom Triage

- Emergency symptoms must receive immediate, prominent guidance.
- The AI must not provide false reassurance.
- The system should ask clarifying questions only when safe.
- Users should be directed to professional care when appropriate.
- Emergency guidance must be localized to the user's country.

### AI Responses

- Clearly identify AI-generated content.
- Use trusted medical sources for retrieval.
- Include uncertainty when evidence is incomplete.
- Prevent unsupported diagnoses.
- Add prompt-injection and hallucination defenses.
- Log and review safety-critical failures.

### Medical Reports

- Preserve the original uploaded report.
- Show extracted values with their source location where possible.
- Preserve units and laboratory reference ranges.
- Require confirmation of important findings.
- Do not automatically change treatment based on extracted text.

---

## 🚢 Deployment Checklist

Before deploying Cardiex publicly:

### Codebase

- [ ] Select one canonical implementation.
- [ ] Remove or isolate duplicate and legacy code.
- [ ] Align frontend and backend schemas.
- [ ] Remove debug files and test secrets.
- [ ] Add a clear versioning strategy.

### Backend

- [ ] Configure production environment variables.
- [ ] Use PostgreSQL or another supported production database.
- [ ] Add database migrations.
- [ ] Configure HTTPS.
- [ ] Configure a production ASGI server.
- [ ] Add logging and monitoring.
- [ ] Add health-check endpoints.
- [ ] Add rate limiting.
- [ ] Configure secure CORS.

### Frontend

- [ ] Set the production API URL.
- [ ] Build successfully with `npm run build`.
- [ ] Verify all API routes.
- [ ] Test mobile layouts.
- [ ] Test loading and error states.
- [ ] Restrict public API keys.

### Healthcare and Privacy

- [ ] Review privacy requirements for the target country.
- [ ] Define consent and family-access policies.
- [ ] Define data-retention and deletion policies.
- [ ] Perform a security review.
- [ ] Conduct medical-safety validation.
- [ ] Avoid unsupported diagnostic claims.

---

## ⚠️ Known Limitations

- The repository contains more than one apparent application implementation.
- Backend and frontend schemas need consolidation.
- The custom risk engine should not be treated as clinically validated.
- AI output may be incorrect or incomplete.
- OCR can misread medical values.
- External AI and map integrations may require additional credentials.
- Localhost configuration is intended for development.
- Production deployment requires additional security, database, monitoring, and privacy work.
- The exact active endpoint set should be confirmed using the selected backend's OpenAPI documentation.

---

## 🔮 Future Enhancements

### Product Enhancements

- Wearable-device integration
- Bluetooth health-device support
- Detailed longitudinal health trends
- Personalized educational plans
- Appointment and follow-up reminders
- Caregiver notifications with consent
- Multilingual support
- Offline-friendly data entry

### AI and Intelligence Enhancements

- Evidence-linked medical explanations
- Better retrieval evaluation
- Structured AI outputs
- Confidence and uncertainty indicators
- Human-review workflows
- Clinical expert validation
- Safer emergency-intent detection
- Automated evaluation of hallucinations and unsafe outputs

### Engineering Enhancements

- Unified monorepo architecture
- Shared API schema generation
- Database migrations
- Background jobs for OCR and report processing
- Automated CI/CD
- Observability and monitoring
- End-to-end testing
- Security scanning
- Accessibility testing

---

## 🤝 Contributing

Contributions are welcome.

### Suggested Workflow

1. Create a feature branch:

```bash
git checkout -b feature/your-feature-name
```

2. Make focused changes.
3. Add or update tests.
4. Run backend tests.
5. Run frontend lint and build checks.
6. Update documentation.
7. Open a pull request with:
   - A clear summary
   - Screenshots for UI changes
   - API changes
   - Testing evidence
   - Security or privacy considerations

### Commit Message Examples

```text
feat: add health metric history
fix: validate risk assessment inputs
docs: update local setup instructions
security: restrict family profile access
test: add symptom triage boundary cases
```

---

## 👥 Contributors

Cardiex is developed by:

| S. No. | Contributor Name |
|--------|------------------|
| 1 | RB SHANJU VIKASHINI |
| 2 | ARJUN R K |
| 3 | SIRANJEEV DHARSON |


---

## 📄 License

No license file was confirmed in the supplied project structure.

Before publishing the repository publicly, add an appropriate license, such as MIT, Apache-2.0, or another license selected by the project owners.

Example placeholder:

```text
Copyright © 2026 Cardiex Contributors.

All rights reserved unless a separate license is provided.
```

---

## ⭐ Project Summary

Cardiex aims to make cardiac-health information more organized, understandable, and actionable through a combination of:

- Health-profile management
- Explainable risk screening
- Symptom support
- AI-assisted education
- Medical-report processing
- Health analytics
- Medication organization
- Family-centered support
- Emergency guidance

The long-term vision is to build a secure, explainable, and clinically responsible cardiac-health support platform that helps users understand their health information and make better-informed decisions with qualified healthcare professionals.
