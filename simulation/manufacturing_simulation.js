/**
 * CASE STUDY: AutoParts Inc. Smart Manufacturing
 * Simulation of "Eagle Eye" Quality Control Agent
 * * Logic:
 * 1. Simulate Input (Camera detects part)
 * 2. Process Logic (AI Agent decides Pass/Fail)
 * 3. Output Action (Slack Alert vs Database Log)
 */

function runSimulation() {
    console.log("--- Starting AutoParts Inc. Quality Control Agent ---\n");

    // 1. Simulate Camera Input (The 'Code' Node)
    const mockCameraInput = generateMockData();
    console.log(`[CAMERA] Detected Item: ${mockCameraInput.item_id}`);
    console.log(`[AI VISION] Analysis: ${JSON.stringify(mockCameraInput)}`);

    // 2. The Logic (The 'If' Node)
    if (mockCameraInput.quality_status === 'FAIL') {
        handleDefect(mockCameraInput);
    } else {
        logProduction(mockCameraInput);
    }
}

// Mimics the random data generation from our n8n Code Node
function generateMockData() {
    const isDefect = Math.random() > 0.7; // 30% chance of defect for simulation
    const status = isDefect ? 'FAIL' : 'PASS';
    // Lower confidence if it's a fail, just for realism
    const confidence = isDefect 
        ? (Math.random() * (0.90 - 0.75) + 0.75).toFixed(2)
        : (Math.random() * (0.99 - 0.90) + 0.90).toFixed(2);

    return {
        item_id: `GEAR-BOX-${Math.floor(Math.random() * 10000)}`,
        quality_status: status,
        ai_confidence: parseFloat(confidence),
        timestamp: new Date().toISOString()
    };
}

// Path A: The Alert (True Branch)
function handleDefect(data) {
    console.log(`\n❌ [ACTION: ALERT] Defect detected!`);
    console.log(`   -> Sending Slack Notification to #floor-manager`);
    console.log(`   -> Stopping Conveyor Belt 3`);
    console.log(`   -> Reason: Confidence score ${data.ai_confidence}`);
}

// Path B: The Log (False Branch)
function logProduction(data) {
    console.log(`\n✅ [ACTION: LOG] Quality check passed.`);
    console.log(`   -> Logging to PostgresDB: ID ${data.item_id}`);
    console.log(`   -> Incrementing daily production counter.`);
}

// Run the simulation
runSimulation();