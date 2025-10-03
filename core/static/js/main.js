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

const routes = {
  "/create": "/page/?name=create",
  "/home/": "/page/?name=main",
  
};

// function for laoding html code from the html files
function loadHtml(file) {
  return fetch(file).then((res) => {
    if (!res.ok) throw new Error("failed to load file : " + file);
    return res.text();
  });
}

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
  const container = document.getElementById("box");
  const file = routes[path];
  // console.log(routes[path]);
  if (!file) {
    container.innerHTML = `<h1>404 - Page not found </h1> ${path}`;
    return;
  }
  window.history.pushState({}, "", window.location.origin + path);
  loadHtml(file)
    .then((html) => {
      // console.log(html);
      container.innerHTML = html;
    })
    .catch((err) => {
      // console.log(err);

      container.innerHTML = "<h1>Error loading page</h1>";
    });
}

navigate(window.location.pathname);
// console.log(window.location.pathname);

// using loadhtml function to load html file that have the code for diffrent pages and making route for acccesing these pages
