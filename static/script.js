async function checkGuess() {

let guess = document.getElementById("guessInput").value;

const response = await fetch("/guess", {
    method: "POST",

    headers: {
        "Content-Type": "application/json"
    },

    body: JSON.stringify({
        guess: guess
    })
});

const data = await response.json();

document.getElementById("message").innerText =
    data.result;

document.getElementById("attempts").innerText =
    data.attempts;

if(data.score){
    document.getElementById("score").innerText =
        data.score;

    document.getElementById("highscore").innerText =
        data.high_score;
}

}