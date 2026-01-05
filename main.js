const { encrypt, decrypt, generateKey } = require('@dev_innovations_labs/dil-gcm-envelope');

async function basicExample() {
  
  const key = await generateKey();
  console.log('Generated Key:', key.toString('hex'));
  
  const plaintext = 'Hello message!';
  console.log('Original Text:', plaintext);
  
  const encrypted = await encrypt(plaintext, key);
  console.log('Encrypted:', encrypted);
  
  const decrypted = await decrypt(encrypted, key);
  console.log('Decrypted Text:', decrypted);
}


async function jsonExample() {
  
  const key = await generateKey();
  
  const userData = {
    name: 'abcd',
    email: 'abc@example.com',
    age: 30,
  };
  
  console.log('Original Data:', userData);
  
  const dataString = JSON.stringify(userData);
  const encrypted = await encrypt(dataString, key);
  console.log('Encrypted Data:', encrypted);
  
  const decryptedString = await decrypt(encrypted, key);
  const decryptedData = JSON.parse(decryptedString);
  console.log('Decrypted Data:', decryptedData);
}


async function advancedExample() {
  
  const key = await generateKey();
  const plaintext = 'Sensitive data requiring additional security';
  
  const options = {
    aad: Buffer.from('additional-auth-data'),
    tagLength: 16 
  };
  
  const encrypted = await encrypt(plaintext, key, options);
  console.log('Encrypted with AAD:', encrypted);
  
  const decrypted = await decrypt(encrypted, key, options);
  console.log('Decrypted:', decrypted);
}

async function errorHandlingExample() {
  
  const key = await generateKey();
  const wrongKey = await generateKey();
  
  try {
    const plaintext = 'Secret message';
    const encrypted = await encrypt(plaintext, key);
    
    const decrypted = await decrypt(encrypted, wrongKey);
    console.log('Decrypted:', decrypted);
  } catch (error) {
    console.log('Decryption failed with wrong key:', error.message);
  }
  
  try {
    const decrypted = await decrypt('invalid-data', key);
  } catch (error) {
    console.log('Invalid data error:', error.message);
  }
}

async function runAllExamples() {
  try {
    await basicExample();
    await jsonExample();
    await advancedExample();
    await errorHandlingExample();
  } catch (error) {
    console.error('Error running examples:', error);
  }
}

runAllExamples();