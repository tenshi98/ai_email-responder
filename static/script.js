/**
 * @file Lógica de la interfaz de AI Email Responder.
 *
 * Toda la comunicación con el backend se realiza con `fetch`. Las respuestas
 * del modelo se insertan en el DOM mediante `textContent`, nunca con
 * `innerHTML`, para evitar inyección de HTML.
 */

"use strict";

/** Formulario principal de la aplicación. */
const form = document.getElementById("app-form");
/** Salida donde se muestra el resultado. */
const output = document.getElementById("output");
/** Botón que envía el formulario. */
const submitButton = document.getElementById("submit-button");

/**
 * Sustituye el contenido de la salida por texto plano.
 *
 * @param {string} text - Texto a mostrar.
 * @returns {void}
 */
function setOutput(text) {
    output.textContent = text;
}

/**
 * Muestra un mensaje de error en la salida.
 *
 * @param {string} message - Texto del error.
 * @returns {void}
 */
function showError(message) {
    output.textContent = `Error: ${message}`;
}

/**
 * Envía el formulario al backend y pinta la respuesta.
 *
 * @async
 * @param {SubmitEvent} event - Evento de envío del formulario.
 * @returns {Promise<void>} No devuelve valor; actualiza el DOM.
 */
async function handleSubmit(event) {
    event.preventDefault();

    const formData = new FormData(form);

    // Los campos opcionales vacíos no se envían para no romper la validación.
    for (const [key, value] of [...formData.entries()]) {
        if (typeof value === "string" && value.trim() === "") {
            formData.delete(key);
        }
    }

    submitButton.disabled = true;
    setOutput("Procesando...");

    try {
        const response = await fetch("/email/", {
            method: "POST",
            body: formData,
        });
        const data = await response.json().catch(() => ({}));

        if (!response.ok) {
            showError(data.detail || "Failed to process the request.");
            return;
        }

        setOutput(data.email);
    } catch (error) {
        showError("Failed to process the request.");
    } finally {
        submitButton.disabled = false;
    }
}

document.addEventListener("DOMContentLoaded", () => {
    form.addEventListener("submit", handleSubmit);
});
