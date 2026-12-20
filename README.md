# Pasi-ara
Community food rescue portal with verified voice intake, zone matching, volunteer dispatch, dual-OTP handover, and an AI voice help desk,DynamoDB-backed API ready.
## Summary
Adds the complete **Pasi Ara** web portal (`index.html`) to `main` with five integrated tabs, registration verification, dual-OTP handover, and an AI voice help desk.

## What's Included
- **1. Voice Intake (Verified):** Supports Single Person IDs (`SGL-*` / `NEEDY-*`, capped at **1 meal**), Family IDs (`FAM-*`, including 2-member households like `FAM-002` up to 6 members), and Community Cluster IDs (`COM-*`). Blocks ineligible IDs (e.g., `NEEDY-999`).
- **2. Association:** Zone-matching gate for surplus batches with authorized volunteer rosters and broadcast dispatch.
- **3. Event Manager:** Surplus food posting form, nearby demand alerts, and 4-digit Pickup OTP verification before handover.
- **4. Delivery:** Authorized volunteer view with atomic Accept/Unavailable fallback and dual-OTP delivery confirmation (4-digit pickup + 5-digit delivery OTP).
- **5. NGO Eligibility:** Monthly audit dashboard with 15 dummy audited IDs, dynamic monthly eligibility rotation, an inline SVG survey trend graph, and toggle sync straight to Voice Intake.
- **AI Help Desk:** Floating voice/text assistant for quick tab navigation and status checks.

## Testing Notes
- Load sample data using **Load Sample Data** in the header bar.
- Test `SGL-101` (1 meal), `FAM-002` (2 meals), and `NEEDY-999` (blocked) in Voice Intake.
- Verify month-to-month eligibility flips in the **5. NGO Eligibility** tab using **Simulate Next Month Rotation**.
- Walk through the Accept → Pickup OTP → Delivery OTP flow across **Event Manager** and **Delivery**.
## Architecture & Setup Notes

### Simulated in the Browser (`index.html`)
- **UI & 5-Tab Workflow:** Voice Intake, Association, Event Manager, Delivery, NGO Eligibility, and the floating AI Help Desk run client-side.
- **Sample Data & Audits:** Dummy IDs, monthly eligibility rotations, inline SVG trend graphs, and `Load Sample Data` / `Simulate Next Month Rotation` state changes are simulated locally in the browser.
- **OTP & Dispatch Flows:** Zone matching, broadcast dispatch, 4-digit pickup OTP, and 5-digit delivery OTP checks are modeled in the frontend prototype.

### Backend & AWS / DynamoDB (`backend.py`)
- **SDK Integration:** Uses `boto3` (`requirements.txt`) to connect to Amazon DynamoDB (`ap-south-1`).
- **Table & Sample Item:** Configures the `AnnadanaBatches` table (`batch_id` hash key, `PAY_PER_REQUEST` billing) and writes/reads a sample `DEMO-1` record (`Zone-02 (Avadi)`, `35` meals, `OPEN`).
- **Current Local Target:** Pointed at `http://localhost:8000` with local placeholder credentials for offline/local testing; swap in real AWS credentials and a live DynamoDB endpoint/API layer for production deployment.

### Local Setup
1. Open `index.html` directly in a browser (or serve the folder with a local static server) to test the portal UI.
2. For the backend script:
   ```bash
   pip install -r requirements.txt
   python backend.py
