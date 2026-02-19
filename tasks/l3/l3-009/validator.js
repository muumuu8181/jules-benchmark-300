function isValidEmail(email) {
  const re = /^[\w]+@[\w]+\.[\w]+$/;
  return re.test(email);
}

function isValidPhone(phone) {
  return /^[0-9]{10,11}$/.test(phone.replace(/-/g, ""));
}

function isValidUrl(url) {
  try {
    new URL(url);
    return true;
  } catch {
    return false;
  }
}

module.exports = { isValidEmail, isValidPhone, isValidUrl };
