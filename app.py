import os
import json
from flask import Flask, jsonify
from PyPDF2 import PdfReader
import re

app = Flask(__name__)
app.config.from_object("config")

# Predefined word groups
WORD_GROUPS = {
    "colours": {
        "red": [
            {"word/phrase": "Challenging", "count": 0},
            {"word/phrase": "Concerning", "count": 0},
            {"word/phrase": "Competitive", "count": 0},
            {"word/phrase": "Difficult", "count": 0},
            {"word/phrase": "Lower", "count": 0},
            {"word/phrase": "Tough", "count": 0},
            {"word/phrase": "Below expectations", "count": 0},
            {"word/phrase": "Impact", "count": 0},
            {"word/phrase": "Unpredictable", "count": 0}
        ],
        "orange": [
            {"word/phrase": "Cash", "count": 0},
            {"word/phrase": "In line with expectations", "count": 0}
        ],
        "green": [
            {"word/phrase": "exceeding expectations", "count": 0},
            {"word/phrase": "positive", "count": 0},
            {"word/phrase": "favorable", "count": 0},
            {"word/phrase": "profit up", "count": 0},
            {"word/phrase": "excellent", "count": 0},
            {"word/phrase": "Transformational", "count": 0}
        ],
        "blue": [
            {"word/phrase": "debt", "count": 0},
            {"word/phrase": "borrowings", "count": 0},
            {"word/phrase": "dividend", "count": 0}
        ]
    }
}


@app.route('/wordcount', methods=['GET'])
def get_word_count():
    try:
        # Path to the PDF volume
        pdf_dir = app.config.get('PDF_PATH')
        pdf_files = [f for f in os.listdir(pdf_dir) if f.endswith('.pdf')]

        if not pdf_files:
            return jsonify({"error": f"No PDF files found in the volume - {pdf_dir}"}), 404

        # Process the first PDF found
        pdf_path = os.path.join(pdf_dir, pdf_files[0])
        text = ""

        # Extract text from PDF
        with open(pdf_path, 'rb') as file:
            pdf = PdfReader(file)
            for page in pdf.pages:
                text += page.extract_text() or ""

        # Initialize result with zero counts
        result = WORD_GROUPS.copy()

        # Count occurrences of each word/phrase (case-insensitive)
        for color in result["colours"]:
            for item in result["colours"][color]:
                phrase = item["word/phrase"]
                # Use regex to count whole words/phrases, case-insensitive
                pattern = r'\b' + re.escape(phrase) + r'\b'
                count = len(re.findall(pattern, text, re.IGNORECASE))
                item["count"] = count

        return jsonify(result), 200

    except Exception as e:
        return jsonify({"error": str(e)}), 500


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5001)
