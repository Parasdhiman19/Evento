//  side bar expension and contraction work
const sidebar = document.getElementById("side_bar");
let isResizing = false;

document.addEventListener("mousedown", function (e) {
  const rect = sidebar.getBoundingClientRect();

  // If mouse is within 5px of the right edge
  if (e.clientX >= rect.right - 5 && e.clientX <= rect.right) {
    isResizing = true;
    document.body.style.cursor = "ew-resize";
    e.preventDefault(); // prevent text highlighting
  }
});

document.addEventListener("mousemove", function (e) {
  if (!isResizing) return;

  // Set new width based on mouse X position
  const newWidth = e.clientX;
  sidebar.style.width = `${newWidth}px`;
});

document.addEventListener("mouseup", function () {
  if (isResizing) {
    isResizing = false;
    document.body.style.cursor = "default";
  }
});

// single page work
document.addEventListener("click", function (e) {
  let target = e.target.matches("[data-link]");
  if (target) {
    e.preventDefault();
    const url = e.target.getAttribute("href");
    if (url) {
      navigate(url);
    }
  }
});

function navigate(path) {
  window.history.pushState({}, "", window.location.origin + path);
  document.getElementById("box").innerHTML = routes[path];
}

const routes = {
  "/create": "<h1>this is create</h1>",
  "/home/": "<h1>this is home</h1>",
};

navigate(window.location.pathname);

// using loadhtml function to load html file that have the code for diffrent pages and making route for acccesing these pages
