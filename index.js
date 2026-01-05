// Install: npm install @dev_innovations_labs/dil-gcm-envelope
const { encrypt, decrypt } = require("@dev_innovations_labs/dil-gcm-envelope");

const express = require("express");
const axios = require("axios");

const app = express();
app.use(express.json());

// Shared secret with Python service
const SHARED_SECRET = process.env.ENCRYPTION_KEY || "shared-secret-key-2024";


// Example 1: Send encrypted request to Python AI service
app.post("/api/analyze", async (req, res) => {
  try {
    const userInput = req.body.text;

    // Prepare data for Python AI service
    const requestData = {
      text: userInput,
      model: "gpt-4",
      timestamp: new Date().toISOString(),
    };

    console.log("📤 Sending to Python AI:", requestData);

    // Encrypt request (SHA-256 mode for compatibility)
    const encrypted = encrypt(SHARED_SECRET, requestData);

    console.log("🔒 Encrypted envelope:");
    console.log("  payload:", encrypted.payload.substring(0, 60) + "...");
    console.log("  iv:", encrypted.iv);
    console.log("  tag:", encrypted.tag);

    // Send encrypted request to Python service
    const pythonResponse = await axios.post(
      "http://localhost:5000/ai/process",
      {
        payload: encrypted.payload,
        iv: encrypted.iv,
        tag: encrypted.tag,
      }
    );

    // Decrypt Python's response
    const decryptedResponse = decrypt(SHARED_SECRET, {
      payload: pythonResponse.data.payload,
      iv: pythonResponse.data.iv,
      tag: pythonResponse.data.tag,
    });

    console.log("📥 Decrypted Python response:", decryptedResponse);

    // Send response to client
    res.json({
      success: true,
      result: decryptedResponse,
    });
  } catch (error) {
    console.error("Error:", error.message);
    res.status(500).json({ error: error.message });
  }
});


// Example 2: Receive encrypted request from Python
app.post("/api/callback", (req, res) => {
  try {
    const { payload, iv, tag } = req.body;

    console.log("📥 Received encrypted request from Python");

    // Decrypt request
    const decryptedData = decrypt(SHARED_SECRET, { payload, iv, tag });

    console.log("🔓 Decrypted data:", decryptedData);

    // Process the data
    const result = {
      status: "processed",
      original: decryptedData,
      processedAt: new Date().toISOString(),
    };

    // Encrypt response
    const encrypted = encrypt(SHARED_SECRET, result);

    // Send encrypted response
    res.json({
      payload: encrypted.payload,
      iv: encrypted.iv,
      tag: encrypted.tag,
    });
  } catch (error) {
    console.error("Decryption error:", error.message);
    res.status(400).json({ error: "Invalid encrypted data" });
  }
});


app.listen(3000, () => {
  console.log("🚀 Node.js server running on port 3000");
  console.log(
    "🔑 Using encryption key:",
    SHARED_SECRET.substring(0, 10) + "..."
  );
});
