import requests

def load_courses_from_moodle():
    token = "c55d95f69f91fc4cfc80f50313446347"
    base_url = "http://localhost/moodle/webservice/rest/server.php"
    function = "core_course_get_courses"
    
    params = {
        "wstoken": token,
        "wsfunction": function,
        "moodlewsrestformat": "json"
    }

    response = requests.get(base_url, params=params)
    courses_data = response.json()

    return [
        {
            "id": c["id"],
            "title": c["fullname"],
            "description": c.get("summary", "")
        }
        for c in courses_data if c.get("summary", "")
    ]
