async function predictFlower() {

    const data = {
        sepal_length: parseFloat(
            document.getElementById("sl").value
        ),

        sepal_width: parseFloat(
            document.getElementById("sw").value
        ),

        petal_length: parseFloat(
            document.getElementById("pl").value
        ),

        petal_width: parseFloat(
            document.getElementById("pw").value
        )
    };

    const response = await fetch(
        "/predict",
        {
            method:"POST",
            headers:{
                "Content-Type":"application/json"
            },
            body:JSON.stringify(data)
        }
    );

    const result = await response.json();

    document.getElementById("result")
        .innerHTML =
        "Prediction: " + result.prediction;
}