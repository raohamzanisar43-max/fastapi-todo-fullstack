// Frontend logic for the Todo List application

const API_BASE_URL = "http://localhost:8000";

const elements = {
  addTaskForm: document.getElementById("addTaskForm"),
  taskTitle: document.getElementById("taskTitle"),
  taskDescription: document.getElementById("taskDescription"),
  tasksList: document.getElementById("tasksList"),
  emptyState: document.getElementById("emptyState"),
  totalTasks: document.getElementById("totalTasks"),
  completedTasks: document.getElementById("completedTasks"),
  pendingTasks: document.getElementById("pendingTasks"),
  filterStatus: document.getElementById("filterStatus"),
  clearCompleted: document.getElementById("clearCompleted"),
  loadingOverlay: document.getElementById("loadingOverlay"),
  editModal: document.getElementById("editModal"),
  closeModal: document.getElementById("closeModal"),
  cancelEdit: document.getElementById("cancelEdit"),
  editTaskForm: document.getElementById("editTaskForm"),
  editTaskId: document.getElementById("editTaskId"),
  editTaskTitle: document.getElementById("editTaskTitle"),
  editTaskDescription: document.getElementById("editTaskDescription"),
  editTaskCompleted: document.getElementById("editTaskCompleted"),
};

function showLoading() {
  if (elements.loadingOverlay) {
    elements.loadingOverlay.style.display = "flex";
  }
}

function hideLoading() {
  if (elements.loadingOverlay) {
    elements.loadingOverlay.style.display = "none";
  }
}

function showToast(message, type = "info") {
  // Simple toast implementation; can be styled later if desired
  console.log(`[${type.toUpperCase()}] ${message}`);
}

async function api(path, options = {}) {
  const url = `${API_BASE_URL}${path}`;
  const config = {
    headers: {
      "Content-Type": "application/json",
    },
    ...options,
  };

  showLoading();
  try {
    const response = await fetch(url, config);
    const contentType = response.headers.get("content-type") || "";
    const isJson = contentType.includes("application/json");
    const data = isJson ? await response.json() : null;

    if (!response.ok) {
      const detail = data && data.detail ? data.detail : response.statusText;
      throw new Error(detail);
    }

    return data;
  } finally {
    hideLoading();
  }
}

function renderTasks(tasks) {
  elements.tasksList.innerHTML = "";

  if (!tasks || tasks.length === 0) {
    elements.emptyState.style.display = "block";
    return;
  }

  elements.emptyState.style.display = "none";

  tasks.forEach((task) => {
    const item = document.createElement("div");
    item.className = "task-item fade-in" + (task.completed ? " completed" : "");

    const header = document.createElement("div");
    header.className = "task-header";

    const title = document.createElement("h3");
    title.className = "task-title";
    title.textContent = task.title;

    const checkboxLabel = document.createElement("label");
    checkboxLabel.className = "checkbox-label";
    checkboxLabel.innerHTML = `
      <input type="checkbox" ${task.completed ? "checked" : ""}>
      <span class="checkmark"></span>
      ${task.completed ? "Completed" : "Mark complete"}
    `;

    header.appendChild(title);
    header.appendChild(checkboxLabel);

    const description = document.createElement("p");
    description.className = "task-description";
    description.textContent = task.description || "No description";

    const meta = document.createElement("div");
    meta.className = "task-meta";
    const createdAt = new Date(task.created_at);
    const updatedAt = new Date(task.updated_at);
    meta.textContent = `Created: ${createdAt.toLocaleString()} • Updated: ${updatedAt.toLocaleString()}`;

    const actions = document.createElement("div");
    actions.className = "task-actions";

    const editBtn = document.createElement("button");
    editBtn.className = "btn btn-secondary";
    editBtn.innerHTML = '<i class="fas fa-edit"></i> Edit';
    editBtn.addEventListener("click", () => openEditModal(task));

    const deleteBtn = document.createElement("button");
    deleteBtn.className = "btn btn-danger";
    deleteBtn.innerHTML = '<i class="fas fa-trash"></i> Delete';
    deleteBtn.addEventListener("click", async () => {
      if (!confirm("Are you sure you want to delete this task?")) return;
      try {
        await api(`/tasks/${task.id}`, { method: "DELETE" });
        showToast("Task deleted", "success");
        await reloadData();
      } catch (error) {
        showToast(error.message, "error");
      }
    });

    actions.appendChild(editBtn);
    actions.appendChild(deleteBtn);

    item.appendChild(header);
    item.appendChild(description);
    item.appendChild(meta);
    item.appendChild(actions);

    const checkboxInput = checkboxLabel.querySelector("input[type='checkbox']");
    checkboxInput.addEventListener("change", async (event) => {
      const completed = event.target.checked;
      try {
        await api(`/tasks/${task.id}`, {
          method: "PUT",
          body: JSON.stringify({ completed }),
        });
        showToast("Task updated", "success");
        await reloadData();
      } catch (error) {
        showToast(error.message, "error");
        event.target.checked = !completed;
      }
    });

    elements.tasksList.appendChild(item);
  });
}

function openEditModal(task) {
  elements.editTaskId.value = task.id;
  elements.editTaskTitle.value = task.title;
  elements.editTaskDescription.value = task.description || "";
  elements.editTaskCompleted.checked = !!task.completed;
  elements.editModal.style.display = "block";
}

function closeEditModal() {
  elements.editModal.style.display = "none";
}

async function loadTasks() {
  const filterValue = elements.filterStatus.value || "all";
  const tasks = await api(`/tasks?status_filter=${encodeURIComponent(filterValue)}`);
  renderTasks(tasks);
}

async function loadStatistics() {
  const stats = await api("/tasks/statistics");
  elements.totalTasks.textContent = stats.total;
  elements.completedTasks.textContent = stats.completed;
  elements.pendingTasks.textContent = stats.pending;
}

async function reloadData() {
  await Promise.all([loadTasks(), loadStatistics()]);
}

function registerEventListeners() {
  if (elements.addTaskForm) {
    elements.addTaskForm.addEventListener("submit", async (event) => {
      event.preventDefault();
      const title = elements.taskTitle.value.trim();
      const description = elements.taskDescription.value.trim();
      if (!title) return;

      try {
        await api("/tasks", {
          method: "POST",
          body: JSON.stringify({ title, description: description || null }),
        });
        elements.taskTitle.value = "";
        elements.taskDescription.value = "";
        showToast("Task created", "success");
        await reloadData();
      } catch (error) {
        showToast(error.message, "error");
      }
    });
  }

  if (elements.filterStatus) {
    elements.filterStatus.addEventListener("change", loadTasks);
  }

  if (elements.clearCompleted) {
    elements.clearCompleted.addEventListener("click", async () => {
      if (!confirm("Clear all completed tasks?")) return;
      try {
        await api("/tasks/completed", { method: "DELETE" });
        showToast("Completed tasks cleared", "success");
        await reloadData();
      } catch (error) {
        showToast(error.message, "error");
      }
    });
  }

  if (elements.closeModal) {
    elements.closeModal.addEventListener("click", closeEditModal);
  }
  if (elements.cancelEdit) {
    elements.cancelEdit.addEventListener("click", closeEditModal);
  }

  window.addEventListener("click", (event) => {
    if (event.target === elements.editModal) {
      closeEditModal();
    }
  });

  if (elements.editTaskForm) {
    elements.editTaskForm.addEventListener("submit", async (event) => {
      event.preventDefault();
      const id = elements.editTaskId.value;
      const title = elements.editTaskTitle.value.trim();
      const description = elements.editTaskDescription.value.trim();
      const completed = elements.editTaskCompleted.checked;

      if (!id || !title) return;

      try {
        await api(`/tasks/${id}`, {
          method: "PUT",
          body: JSON.stringify({
            title,
            description: description || null,
            completed,
          }),
        });
        showToast("Task updated", "success");
        closeEditModal();
        await reloadData();
      } catch (error) {
        showToast(error.message, "error");
      }
    });
  }
}

document.addEventListener("DOMContentLoaded", async () => {
  registerEventListeners();
  try {
    await reloadData();
  } catch (error) {
    showToast("Unable to load tasks. Please make sure the backend is running.", "error");
  }
});

