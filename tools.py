from langchain_core.tools import StructuredTool
from pydantic import BaseModel, Field

# ============================================
# KNOWLEDGE DATABASE - Add your Q&A here!
# ============================================
# Format: "keyword": "Answer text"
# The system will match user questions to these keywords
INFO_DB = {
    # Academic Information
    "exam_dates": "Finals are Dec 15th to Dec 20th.",
    "exam_schedule": "Finals are Dec 15th to Dec 20th.",
    "exams": "Finals are Dec 15th to Dec 20th.",
    "final_exam": "Finals are Dec 15th to Dec 20th.",
    
    # Library Information
    "library_hours": "Open 8 AM to 10 PM daily.",
    "library": "Open 8 AM to 10 PM daily.",
    "library_timing": "Open 8 AM to 10 PM daily.",
    
    # Contact Information
    "registrar_email": "registrar@university.edu",
    "registrar": "registrar@university.edu",
    "registrar_contact": "registrar@university.edu",
    
    # Add more Q&A pairs below:
    "tuition_fee": "Tuition fee for undergraduate programs is $15,000 per semester.",
    "tuition": "Tuition fee for undergraduate programs is $15,000 per semester.",
    "fee": "Tuition fee for undergraduate programs is $15,000 per semester.",
    
    "admission_deadline": "Fall admission deadline is May 1st, Spring admission deadline is November 1st.",
    "admission": "Fall admission deadline is May 1st, Spring admission deadline is November 1st.",
    "application_deadline": "Fall admission deadline is May 1st, Spring admission deadline is November 1st.",
    
    "cafeteria_hours": "Cafeteria is open from 7 AM to 8 PM on weekdays, and 9 AM to 6 PM on weekends.",
    "cafeteria": "Cafeteria is open from 7 AM to 8 PM on weekdays, and 9 AM to 6 PM on weekends.",
    "food": "Cafeteria is open from 7 AM to 8 PM on weekdays, and 9 AM to 6 PM on weekends.",
    
    "parking": "Student parking is available in lots A, B, and C. Parking permit costs $50 per semester.",
    "parking_fee": "Student parking is available in lots A, B, and C. Parking permit costs $50 per semester.",
    
    "student_id": "You can get your student ID from the Student Services office, Room 101, between 9 AM to 5 PM.",
    "id_card": "You can get your student ID from the Student Services office, Room 101, between 9 AM to 5 PM.",
    
    "gym_hours": "The gym is open from 6 AM to 10 PM on weekdays and 8 AM to 8 PM on weekends.",
    "gym": "The gym is open from 6 AM to 10 PM on weekdays and 8 AM to 8 PM on weekends.",
    "fitness_center": "The gym is open from 6 AM to 10 PM on weekdays and 8 AM to 8 PM on weekends.",
    
    "wifi_password": "The campus WiFi password is 'Student2024'. Connect to 'University-WiFi' network.",
    "wifi": "The campus WiFi password is 'Student2024'. Connect to 'University-WiFi' network.",
    "internet": "The campus WiFi password is 'Student2024'. Connect to 'University-WiFi' network.",
}

class LookupInfo(BaseModel):
    """Look up specific university information based on a query.
    
    Useful for finding information about: exams, library, registrar, tuition, admission, 
    cafeteria, parking, student ID, gym, wifi, and other university-related topics.
    """
    query: str = Field(description="The search query to look up information about (e.g., 'exam dates', 'library hours', 'tuition fee', 'parking', etc.)")

def lookup_info_func(query: str) -> str:
    """Look up specific university information based on a query.
    
    This tool searches the university database for information about various topics.
    
    Args:
        query: The search query to look up information about
    
    Returns:
        The relevant information from the university database
    """
    query_lower = query.lower().strip()
    
    # Remove common question words for better matching
    question_words = ["what", "when", "where", "who", "how", "is", "are", "the", "a", "an"]
    query_words = [word for word in query_lower.split() if word not in question_words]
    query_clean = " ".join(query_words)
    
    # Try exact matches first
    for key, value in INFO_DB.items():
        key_lower = key.lower()
        # Check if key or significant part of key is in query
        if (key_lower in query_lower or 
            key_lower.replace("_", " ") in query_lower or 
            key_lower.split("_")[0] in query_lower or
            any(word in key_lower for word in query_words if len(word) > 3)):
            return value
    
    # Try partial word matching
    for key, value in INFO_DB.items():
        key_words = key.replace("_", " ").split()
        if any(key_word in query_lower for key_word in key_words if len(key_word) > 3):
            return value
    
    return "I don't have that specific information in my database. Please contact the university administration for more details."

# Create the tool with explicit name and schema for LangGraph ToolNode
lookup_info = StructuredTool(
    name="lookup_info",
    description="Look up specific university information based on a query. Useful for finding information about exams, library, registrar, tuition, admission, cafeteria, parking, student ID, gym, wifi, and other university-related topics.",
    args_schema=LookupInfo,
    func=lookup_info_func
)

# Export the Pydantic model for Groq tool binding
lookup_info_model = LookupInfo
