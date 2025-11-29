# How to Add More Questions and Answers

This guide will help you easily add more questions and answers to your chatbot.

## Quick Guide

### Step 1: Open the `tools.py` file

All questions and answers are stored in the `INFO_DB` dictionary in `tools.py`.

### Step 2: Add Your Q&A

Find the `INFO_DB` dictionary (around line 9) and add your entries in this format:

```python
INFO_DB = {
    # ... existing entries ...
    
    # Your new entry:
    "keyword": "Your answer text here",
    "another_keyword": "Another answer text here",
}
```

### Step 3: Add Multiple Keywords for the Same Answer

To make the same answer match different questions, add multiple keywords pointing to the same answer:

```python
"scholarship": "Scholarships are available for students with GPA above 3.5. Apply by March 1st.",
"scholarship_info": "Scholarships are available for students with GPA above 3.5. Apply by March 1st.",
"financial_aid": "Scholarships are available for students with GPA above 3.5. Apply by March 1st.",
```

## Examples

### Example 1: Adding Course Information

```python
"course_schedule": "Spring semester courses start on January 15th. Check the portal for your schedule.",
"courses": "Spring semester courses start on January 15th. Check the portal for your schedule.",
"class_schedule": "Spring semester courses start on January 15th. Check the portal for your schedule.",
```

### Example 2: Adding Contact Information

```python
"it_support": "IT Support is available at it-support@university.edu or call (555) 123-4567.",
"tech_support": "IT Support is available at it-support@university.edu or call (555) 123-4567.",
"computer_help": "IT Support is available at it-support@university.edu or call (555) 123-4567.",
```

### Example 3: Adding Location Information

```python
"bookstore": "The bookstore is located in Building C, Room 205. Open Monday-Friday 9 AM to 5 PM.",
"book_store": "The bookstore is located in Building C, Room 205. Open Monday-Friday 9 AM to 5 PM.",
"shop": "The bookstore is located in Building C, Room 205. Open Monday-Friday 9 AM to 5 PM.",
```

## Tips for Better Matching

1. **Use Multiple Keywords**: Add variations of the same keyword to catch different ways users might ask:
   ```python
   "dormitory": "Dormitory applications open on April 1st.",
   "dorm": "Dormitory applications open on April 1st.",
   "hostel": "Dormitory applications open on April 1st.",
   "accommodation": "Dormitory applications open on April 1st.",
   ```

2. **Use Common Words**: Include common words people might use:
   ```python
   "fee": "Tuition fee is $15,000 per semester.",
   "cost": "Tuition fee is $15,000 per semester.",
   "price": "Tuition fee is $15,000 per semester.",
   "tuition": "Tuition fee is $15,000 per semester.",
   ```

3. **Be Specific**: Include both general and specific keywords:
   ```python
   "library": "Library is open 8 AM to 10 PM.",
   "library_hours": "Library is open 8 AM to 10 PM.",
   "library_timing": "Library is open 8 AM to 10 PM.",
   ```

## How It Works

The system automatically matches user questions to keywords in the database. It's smart enough to:
- Ignore question words like "what", "when", "where", "how"
- Match partial words
- Handle variations and synonyms

## Testing Your New Q&A

After adding new entries:

1. **Restart the server** (if it's running):
   - Press `Ctrl+C` to stop
   - Run `python run_server.py` again

2. **Test in the browser**:
   - Go to `http://127.0.0.1:8000`
   - Try asking questions using your keywords
   - The chatbot should find and return your answers!

## Current Topics Covered

The system currently includes information about:
- ✅ Exam dates and schedules
- ✅ Library hours
- ✅ Registrar contact
- ✅ Tuition fees
- ✅ Admission deadlines
- ✅ Cafeteria hours
- ✅ Parking information
- ✅ Student ID
- ✅ Gym hours
- ✅ WiFi password

## Need Help?

If a question doesn't match, try:
1. Adding more keyword variations
2. Using simpler, more common words
3. Checking spelling in your keywords

Happy adding! 🚀

