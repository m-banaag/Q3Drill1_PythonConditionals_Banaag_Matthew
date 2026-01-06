from pyscript import display, document

def calcuscore(e):
        document.getElementById("output1").innerHTML = ""
        score1 = document.getElementById("sc1").value
        score2 = document.getElementById("sc2").value
        try:
            # Setting the scores to floats.
            score1 = float(score1)
            score2 = float(score2)
            if score1 > 100 or score2 > 100 or score1 < 0 or score2 < 0:
                # There's no such thing as a score above 100.
                display("You can only input scores from 0 to 100.", target="output1")
            else:
                # Calculating the average of the two scores.
                result = (score1 + score2) / 2
                # Checking if the user passes or fails.
                if result >= 75:
                    status = "Passed! Great job!"
                else:
                    status = "Failed! Do better next time!"
                # Displays the result and status.
                display(f"Average: {result}", target="output1")
                display(f"Status: {status}", target="output1")
        except ValueError:
            # This happens if the input is not a number or is above 100.
            display("Please enter valid numbers.", target="output1")
