const messageinput = document.getElementById('message-input')
const sendButton = document.getElementById('send-button')
const chatContainer = document.querySelector('.chat-container');
const csrfToken = document.querySelector('[name=csrfmiddlewaretoken]').value;

sendButton.addEventListener('click', function(){
   const message = messageinput.value;
   if(!message.trim()){
    alert("empty message cannot be sent.");
   }
   fetch('/career_chatbot/', {
        method:'POST',
        headers:{ 
            'Content-Type' :'application/json',
            'X-CSRFToken':csrfToken
        },
        body: JSON.stringify({ message:message})
    })
    .then(response => response.json())

    .then(data => {
        const usermessage = document.createElement('div');
        usermessage.className = 'user-message';
        usermessage.textContent = message;

        chatContainer.appendChild(usermessage);

        const botMessage = document.createElement('div');
        botMessage.className = 'bot-message';
        botMessage.textContent = data.response;

        chatContainer.appendChild(botMessage);

        messageinput.value = '';
    })

    .catch(error => {
        console.error('Error:', error);
        alert('Something went wrong. Please try again.');
    });
});
