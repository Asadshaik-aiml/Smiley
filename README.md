# Ex07 Smiley Drawing using HTML5 Canvas
## Date:
## AIM:
To design a web application to draw a smiley face using HTML5 Canvas and JavaScript.
## DESIGN STEPS:
### Step 1:
Create an HTML5 web page with a Canvas element for drawing the smiley face.

### Step 2:
Set the width and height of the Canvas and define its drawing area.

### Step 3:
Use JavaScript to obtain the Canvas context and draw the circular face using the arc() method.

### Step 4:
Use different colors and drawing methods to create the face, eyes, nose and smiling mouth.

### Step 5:
Use CSS to create an attractive webpage and properly align the Canvas.

### Step 6:
Validate the HTML and CSS code and execute the web application in Localhost.

## PROGRAM
```
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Smiley Drawing</title>
    <style>
        body {
            background: linear-gradient(135deg, #74ebd5, #acb6e5);
            min-height: 100vh;
            margin: 0;
            display: flex;
            flex-direction: column;
            justify-content: center;
            align-items: center;
            font-family: Arial, sans-serif;
        }

        h1 {
            color: #333;
            margin-bottom: 20px;
        }

        canvas {
            background-color: white;
            border: 4px solid #333;
            border-radius: 15px;
            box-shadow: 0 8px 20px rgba(0, 0, 0, 0.3);
        }
    </style>
</head>
<body>

    <h1>Smiley using HTML5 Canvas</h1>
    <canvas id="smileyCanvas" width="400" height="400"></canvas>

    <script>
        const canvas = document.getElementById('smileyCanvas');
        const ctx = canvas.getContext('2d');

        // Face
        ctx.beginPath();
        ctx.arc(200, 200, 150, 0, Math.PI * 2);
        ctx.fillStyle = '#FFD700';
        ctx.fill();
        ctx.lineWidth = 5;
        ctx.strokeStyle = '#333';
        ctx.stroke();

        // Left eye
        ctx.beginPath();
        ctx.arc(150, 150, 20, 0, Math.PI * 2);
        ctx.fillStyle = 'white';
        ctx.fill();
        ctx.stroke();
        ctx.beginPath();
        ctx.arc(150, 150, 8, 0, Math.PI * 2);
        ctx.fillStyle = 'black';
        ctx.fill();

        // Right eye
        ctx.beginPath();
        ctx.arc(250, 150, 20, 0, Math.PI * 2);
        ctx.fillStyle = 'white';
        ctx.fill();
        ctx.stroke();
        ctx.beginPath();
        ctx.arc(250, 150, 8, 0, Math.PI * 2);
        ctx.fillStyle = 'black';
        ctx.fill();

        // Nose
        ctx.beginPath();
        ctx.moveTo(200, 180);
        ctx.lineTo(190, 215);
        ctx.lineTo(210, 215);
        ctx.closePath();
        ctx.fillStyle = '#FF8C00';
        ctx.fill();

        // Smiling mouth
        ctx.beginPath();
        ctx.arc(200, 230, 70, 0.15 * Math.PI, 0.85 * Math.PI);
        ctx.lineWidth = 6;
        ctx.strokeStyle = '#B71C1C';
        ctx.stroke();
    </script>

</body>
</html>
```

## OUTPUT

<img width="1801" height="913" alt="Screenshot 2026-12-07 160944" src="https://github.com/user-attachments/assets/c359436d-089c-40e3-940e-9bc5aed2e8b2" />


## RESULT
Thus the program for creating Smiley using HTML5 Canvas graphics is successfully executed.
