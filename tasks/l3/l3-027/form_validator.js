function validateName(value) {
  if (!value || typeof value !== "string") return "必須項目です";
  if (value.trim().length < 2) return "2文字以上入力してください";
  if (value.trim().length > 50) return "50文字以内で入力してください";
  return null;
}

function validateTitle(value) {
  if (!value || typeof value !== "string") return "必須項目です";
  if (value.trim().length < 3) return "3文字以上入力してください";
  if (value.trim().length > 100) return "100文字以内で入力してください";
  return null;
}

function validateBio(value) {
  if (!value || typeof value !== "string") return "必須項目です";
  if (value.trim().length < 10) return "10文字以上入力してください";
  if (value.trim().length > 500) return "500文字以内で入力してください";
  return null;
}

module.exports = { validateName, validateTitle, validateBio };
