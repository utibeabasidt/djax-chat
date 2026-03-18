// Function to get the form details and post it to the server
$(document).ready(function () {
  $("#post-form").on("submit", function (e) {
    e.preventDefault(); // prevent page reload

    // Collect values from the form
    let username = $("#username").val();
    let roomName = $("#room_name").val();
    let message = $("#message").val();

    // Send data via AJAX
    $.ajax({
      type: "POST",
      url: "/send_message/", // posting to our server endpoint
      data: {
        username: username,
        room_name: roomName,
        message: message,
        csrfmiddlewaretoken: $("input[name=csrfmiddlewaretoken]").val(),
      },
      success: function (response) {
        console.log("Message sent successfully:", response);
        $("#message").val(""); // clear input field
      },
      error: function (xhr, status, error) {
        console.error("Error sending message:", error);
      },
    });
  });
});

// Function to get messages about a particular room and update it every 1 second
$(document).ready(function () {
  function fetchMessages() {
    let roomName = $("#room_name").val();
    let currentUser = $("#username").val();

    $.ajax({
      type: "GET",
      url: "/get_messages/" + roomName + "/", // adjust to your Django URL pattern
      success: function (response) {
        let messages = response.messages;
        let display = $("#display");
        display.empty(); // clear old messages

        messages.forEach(function (msg) {
          // Add "me" class if the message belongs to the current user
          let wrapperClass = msg.user === currentUser ? "message-wrapper me" : "message-wrapper";

          let messageHtml = `
            <div class="${wrapperClass}">
              <div class="message-container">
                <p>${msg.text}</p>
                <small>${msg.user} • ${msg.date}</small>
              </div>
            </div>
          `;
          display.append(messageHtml);
        });

        // Auto-scroll to bottom
        display.scrollTop(display[0].scrollHeight);
      },
      error: function (xhr, status, error) {
        console.error("Error fetching messages:", error);
      },
    });
  }

  // Fetch messages every 1 second
  setInterval(fetchMessages, 1000);
});
