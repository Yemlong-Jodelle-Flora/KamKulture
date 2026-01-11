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

    function fetchRandomWords() {
        $.getJSON('https://api.jsonsilo.com/demo/cf41e462-6c6c-44aa-bad6-d04ddd8a2f16', function(data) {
            let words = data.words;
            let randomWords = [];
            for (let i = 0; i < 2; i++) {
                let randomIndex = Math.floor(Math.random() * words.length);
                randomWords.push(words[randomIndex]);
            }
            displayMessage(randomWords.join(' '), 'bot');
        }).fail(function() {
            displayMessage('Error: Could not retrieve words.', 'bot');
        });
    }
});
