import pandas as pd

def load_data():
    data = {
        "Job Title": [
            "Data Analyst",
            "Data Scientist",
            "Python Developer",
            "Data Analyst",
            "AI Engineer",
            "Machine Learning Engineer",
            "Cyber Security Analyst",
            "Web Developer",
            "Software Developer",
            "AI Engineer",
            "Web Developer",
            "Software Developer"
        ],

        "Company": [
            "TCS",
            "Infosys",
            "Wipro",
            "Accenture",
            "Google",
            "Amazon",
            "Cisco",
            "Zoho",
            "Microsoft",
            "IBM",
            "Infosys",
            "Capgemini"
        ],

        "Location": [
            "Hyderabad",
            "Bangalore",
            "Chennai",
            "Pune",
            "Bangalore",
            "Hyderabad",
            "Pune",
            "Chennai",
            "Bangalore",
            "Hyderabad",
            "Pune",
            "Chennai"
        ],

        "Salary": [
            600000,
            1200000,
            800000,
            650000,
            1800000,
            1500000,
            1100000,
            700000,
            1300000,
            1600000,
            750000,
            900000
        ],

        "Experience": [
            2,
            3,
            2,
            1,
            3,
            4,
            3,
            2,
            3,
            4,
            1,
            2
        ],

        "Skills": [
            "Python SQL Excel",
            "Python ML SQL",
            "Python Django",
            "Excel SQL",
            "Python AI Deep Learning",
            "Python ML TensorFlow",
            "Networking Security Linux",
            "HTML CSS JavaScript",
            "Java Python OOP",
            "Python AI NLP",
            "React JavaScript",
            "Java Spring Boot"
        ]
    }

    return pd.DataFrame(data)
