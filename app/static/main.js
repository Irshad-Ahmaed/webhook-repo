// Fetch and display events periodically
async function fetchEvents() {
  const res = await fetch("/api/events");
  const data = await res.json();

  const list = document.getElementById("activity");
  list.innerHTML = "";

  data.forEach(ev => {
    const li = document.createElement("li");

    let text = "";

    // Format timestamp to IST
    const time = new Date(ev.timestamp).toLocaleString("en-IN", {
      timeZone: "Asia/Kolkata",
      day: "2-digit",
      month: "long",
      year: "numeric",
      hour: "2-digit",
      minute: "2-digit",
      second: "2-digit",
      hour12: true
    });

    if (ev.action === "PUSH") {
      text = `${ev.author} pushed to ${ev.to_branch} on ${time} IST`;
    }

    if (ev.action === "PULL_REQUEST") {
      text = `${ev.author} submitted a pull request from ${ev.from_branch} to ${ev.to_branch} on ${time} IST`;
    }

    if (ev.action === "MERGE") {
      text = `${ev.author} merged branch ${ev.from_branch} to ${ev.to_branch} on ${time} IST`;
    }

    li.textContent = text;
    list.appendChild(li);
  });
}

// Initial fetch and periodic refresh
fetchEvents();
setInterval(fetchEvents, 15000);
