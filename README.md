# Weather Forecast App 🌤️

## Project Overview
The Weather Forecast App is a Python-based desktop application developed using Tkinter and the OpenWeatherMap API.

This application allows users to search for the current weather details of any city. It displays temperature, feels-like temperature, humidity, weather description, and wind speed.

## Features
- Search weather by city name.
- Display current temperature in Celsius.
- Show feels-like temperature.
- Display humidity percentage.
- Show weather conditions.
- Display wind speed.
- Handle invalid city names and API errors.
- Simple and user-friendly graphical interface.

## Technologies Used
- Python
- Tkinter
- Requests Library
- OpenWeatherMap API
- Python-dotenv

## Project Structure

```text
Weather_API_Project/
│
├── main.py
├── test_api.py
├── .env
├── .gitignore
├── requirements.txt
└── README.md
```

## Installation and Setup

### Step 1: Install Python
Download and install Python from the official website.

### Step 2: Install Required Libraries

Open the terminal and run:

```bash
py -m pip install requests python-dotenv
```

### Step 3: Get API Key
1. Visit https://openweathermap.org/
2. Create an account.
3. Generate an API key.
4. Add the API key to your `.env` file.

Example:

```text
API_KEY=your_api_key_here
```

**Note:** Never share your API key publicly.

### Step 4: Run the Project

Open the project folder in VS Code and execute:

```bash
py main.py
```

## How to Use
1. Open the Weather Forecast App.
2. Enter a city name (e.g., Mumbai).
3. Click on the Search Weather button.
4. View the current weather details.

## Error Handling
The application handles:
- Empty city input.
- Missing API key.
- Invalid city names.
- Internet connection errors.
- Request timeout errors.
- Invalid API responses.

## Learning Outcomes
- Understanding Python API integration.
- Working with JSON responses.
- Using the Requests library.
- Creating GUI applications using Tkinter.
- Handling exceptions in Python.
- Managing API keys using environment variables.

## Future Improvements
- Add a 5-day weather forecast.
- Add weather icons.
- Improve the graphical interface.
- Add temperature-based background changes.

## Author
Python Programming Intern  
InternCircle

## Conclusion
This project helped me understand how to integrate a public API with Python and develop a simple desktop application using Tkinter.
