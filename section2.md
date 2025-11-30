# Section 2: Case Study Analysis

Case Study: Smart Manufacturing Implementation at AutoParts Inc.

## 1. Implementation Strategy
Deploy three specialized AI agents on a unified data bus.

- Agent A — The "Sentinel" (Predictive Maintenance Agent)  
  Role: Reduce unpredictable machine downtime.  
  Function: Connects to IoT vibration and temperature sensors, runs anomaly detection to predict failures, schedules maintenance during non-peak hours, and pre-orders replacement parts.

- Agent B — The "Eagle Eye" (Computer Vision Quality Agent)  
  Role: Reduce defect rate (15%).  
  Function: Uses high-speed cameras and Vision-Language Models (VLM) to inspect parts in real time, verify customizations against order specs, reject defective items, and flag the responsible machine.

- Agent C — The "Scheduler" (Dynamic Supply Chain Agent)  
  Role: Balance rising labor costs and customization demands.  
  Function: Optimizes production scheduling, balances rush/custom orders with batch jobs, and assigns shifts based on task complexity and worker skill.

## 2. ROI and Implementation Timeline

Timeline (12 months)
- Phase 1 (Months 1–3): Pilot "Eagle Eye" on one production line to gather training data.  
- Phase 2 (Months 4–6): Deploy "Sentinel" sensors and integrate with procurement.  
- Phase 3 (Months 7–12): Full rollout of the "Scheduler" across the plant.

Expected ROI
- Quantitative:
  - Defect reduction: Target <2% within 6 months (≈ $200k/year saved in scrap/rework).
  - Downtime: ~30% reduction in unplanned downtime.
  - Labor: ~15% reduction in overtime costs.
- Qualitative:
  - Improved customer satisfaction via faster custom orders.
  - Increased worker safety through predictive maintenance.

## 3. Risks and Mitigation

- Technical Risk: Legacy integration (old machines lack modern APIs)  
  Mitigation: Use retrofit IoT kits (non-invasive sensors) that attach to existing equipment.

- Organizational Risk: Worker pushback (fear of replacement)  
  Mitigation: Position AI as a "co-pilot", offer upskilling, and focus on human oversight roles.

- Ethical Risk: Surveillance/privacy concerns from cameras  
  Mitigation: Implement privacy masking (blur humans), limit processing to mechanical components, enforce data governance policies.

## 4. n8n Workflow Design (Eagle Eye Quality Control)

Architecture blueprint (no live execution):

- Trigger: Webhook receives image data from the production camera.
- Node 1: AI Vision Analysis — call to model (e.g., OpenAI GPT-4o or local LLaVA).
  - Prompt example: "Analyze this image of a car piston. Detect hairline fractures or surface rust. Return JSON: {status: 'PASS'|'FAIL', confidence: float, reason: string}"
- Node 2: IF Switch — evaluate JSON.status

  - FAIL path:
    - Slack: Alert #Floor-Manager with image + AI reasoning.
    - Database/Sheets: Log defect type, machine ID, and timestamp.
    - MQTT (optional): Send "Stop" signal to conveyor.

  - PASS path:
    - Database: Increment daily production count.

JSON response example:
{
  "status": "FAIL",
  "confidence": 0.98,
  "reason": "hairline fracture on piston skirt; localized to machine #7"
}