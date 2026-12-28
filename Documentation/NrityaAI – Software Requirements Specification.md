# NrityaAI: Software Requirements Specification

Harshini · Roll No. E24AI014 · SDNB Vaishnav College for Women · Draft 1

## 1. Purpose

This document states what NrityaAI must do, what each feature takes in and what it gives back. NrityaAI is a web application that helps learners understand Bharatanatyam terms and identify selected hand gestures. It supports a dance teacher and does not replace one.

## 2. Users

- Beginner and intermediate Bharatanatyam students (main users).
- Dance teachers and enthusiasts who want a quick reference.

The first version has no login and serves one learner on a local computer.

## 3. Scope

**Must have:** term search, question answering with sources, a mudra library and mudra recognition from a photo.

**If time allows:** quiz, related topics, progress view and a posture check.

**Mudras in the first model:** Alapadmam, Aralam, Ardhachandran, Ardhapathaka, Bramaram, Chandrakala, Chaturam, Hamsapaksha, Hamsasyam and Kangulam.

## 4. Functional requirements

| ID | Feature | Input | Output | If something goes wrong | Priority |
| --- | --- | --- | --- | --- | --- |
| FR01 | Search | A term | Matching entries | Shows “No matching term found” | Must |
| FR02 | Ask a question | A question in English | An answer built from stored entries | Says it does not have enough information | Must |
| FR03 | Mudra library | A selected mudra | Name, hand shape, uses, image | Shows that the image is unavailable | Must |
| FR04 | Recognise a mudra | A JPG or PNG photo of one hand | Mudra name and confidence score | Asks for a clearer photo if there is no hand or confidence is low | Must |
| FR05 | Explain the result | The recognised mudra | Documented meanings and uses | Says the entry is not yet available | Must |
| FR06 | Show sources | Any entry or answer | Book or website, with page number if known | Marks the entry as unreviewed | Must |
| FR07 | Quiz | Chosen answers | Score and explanations | Asks the learner to answer before submitting | If time allows |
| FR08 | Related topics | A viewed entry | Linked entries | Hides the section | If time allows |
| FR09 | Progress | Saved quiz scores | Past scores and topics | Shows an empty state | If time allows |
| FR10 | Posture check | A full-body photo in Araimandi | Approximate knee angles | Asks for the whole body to be visible | If time allows |

## 5. Non-functional requirements

- **Ease of use:** a new user can search or upload a photo without instructions.
- **Speed (target):** search within 2 seconds and photo recognition within 5 seconds on the development laptop.
- **Upload safety:** only JPG and PNG files up to 5 MB are accepted, and photos are not stored.
- **Accuracy:** answers come only from stored, source-attributed entries.
- **Maintainability:** frontend, backend, models and data are kept in separate folders.

## 6. Tools

React with Vite and Tailwind CSS for the interface; Python and FastAPI for the backend; MediaPipe and scikit-learn for recognition; Sentence Transformers for search; SQLite for data.

## 7. Data

- **Mudra photos:** the Bharatanatyam Mudra Dataset (Balanced) by krithi9977 on Kaggle, licensed CC BY-NC-SA 4.0. Edited copies and duplicates were removed and a new train, validation and test split was made. The first model uses 3,750 photos.
- **Text:** *The Mirror of Gesture* (Coomaraswamy and Duggirala, 1917) and other references, pending teacher review.

## 8. Limitations

- Only the ten listed mudras are recognised. Any other gesture may be wrongly matched, so low-confidence results are rejected.
- The same people may appear in the training and test photos, so new photos are needed for a fair final test.
- A mudra’s meaning depends on context, so the system lists documented uses instead of one fixed meaning.

## 9. Acceptance checks

- Searching a stored term shows its entry and source.
- A question outside the knowledge base gets an “I don’t have enough information” reply.
- A clear photo of a supported mudra returns a name and confidence score.
- A photo with no hand is rejected with a helpful message.
- Recognition results are reported as measured accuracy, precision, recall and F1-score.
