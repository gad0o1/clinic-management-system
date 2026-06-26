document.addEventListener("DOMContentLoaded", () => {
  const forms = document.querySelectorAll(".auth-form");
  forms.forEach((form) => {
    form.addEventListener("submit", () => {
      console.log("Submitting auth form");
    });
  });

  const toggleButton = document.querySelector("[data-toggle-user-form]");
  const formPanel = document.querySelector("[data-user-form-panel]");

  if (toggleButton && formPanel) {
    toggleButton.addEventListener("click", () => {
      formPanel.classList.toggle("is-hidden");
      if (!formPanel.classList.contains("is-hidden")) {
        const firstInput = formPanel.querySelector("input");
        if (firstInput) {
          firstInput.focus();
        }
      }
    });
  }
});
