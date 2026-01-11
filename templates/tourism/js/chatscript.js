$(document).ready(function() {
    $('#send-btn').click(sendMessage);
    $('#user-input').keypress(function(e) {
        if (e.key === 'Enter') {
            sendMessage();
        }
    });

    function sendMessage() {
        let message = $('#user-input').val().trim();
        if (message) {
            displayMessage(message, 'user');
            $('#user-input').val('');
            fetchRandomWords();
        }
    }

    function displayMessage(message, sender) {
        let msgDiv = $('<div class="chat-message ' + sender + '"></div>').text(message);
        $('#chat-box').append(msgDiv);
        $('#chat-box').scrollTop($('#chat-box')[0].scrollHeight); // Scroll to the bottom
    }

    function getResponse(question) {
        let responses = {
            "good morning": {
                reply: "good morning is alleleh",
                response: "alemu! (good morning)"
            },
            "how are you?": {
                reply: "how are you is 'go galia?'",
                response: "mu tioteh (I am fine)"
            },
            "goodbye": {
                reply: "goodbye means wo oh!",
                response: "wo oh!"
            }
        };
    
        let lowerCaseQuestion = question.toLowerCase();
        if (responses[lowerCaseQuestion]) {
            return responses[lowerCaseQuestion];
        } else {
            return { reply: "I don't understand the question.", response: "" };
        }
    }
    
    // Example usage:
    let question = "good morning"; // You can change this to test other questions
    let answer = getResponse(question);
    console.log(answer.reply); // Outputs: good morning is alleleh
    console.log(answer.response); // Outputs: alemu! (good morning)
});
