// test-encryption.js
const { encrypt, decrypt } = require("@dev_innovations_labs/dil-gcm-envelope");

const password = "test-password-123";
const testData = { message: "Hello from Node.js", number: 42 };

console.log("Original:", testData);

async function encryption() {
  // Encrypt
  const encrypted = await encrypt(testData, password);
  console.log("\nEncrypted envelope:");
  console.log("payload:", encrypted);
  // console.log("iv:", encrypted.iv);
  // console.log("tag:", encrypted.tag);
}

async function decryption() {
  // Decrypt
  const decrypted = await decrypt(encrypted, password);
  console.log("\nDecrypted:", decrypted);
  // console.log("Match:", JSON.stringify(testData) === JSON.stringify(decrypted));
}

async function run() {
  await encryption();
  await decryption();
}

run();
