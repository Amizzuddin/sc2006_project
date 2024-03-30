### 1. Use Case Diagram

![alt text](UseCaseDiagram.png)

### 2. Use Case Descriptions

For each use case, we describe its main success scenario, extensions, and any preconditions or postconditions:

- **Submit Parameters**
  - **Preconditions**: User is authenticated, if necessary.
  - **Main Success Scenario**: User submits four parameters, which are validated and accepted by the system.
  - **Extensions**: Invalid parameters are rejected, and the user is prompted to correct them. (not required)
  - **Postconditions**: Parameters are ready for prediction.

- **Get Prediction**
  - **Preconditions**: Four valid parameters have been submitted.
  - **Main Success Scenario**: The system processes the parameters with the ML model and returns the predicted outcome.
  - **Extensions**: N/A.
  - **Postconditions**: The prediction is logged/displayed to the user.

### 3. Class Diagram of Entity Classes

![alt text](ClassDiagram.png)

### 4. Key Boundary and Control Classes

- **Boundary Classes**: `PredictionAPIController` (handles HTTP requests for submitting parameters and fetching predictions), `UserAuthController` (manages user authentication and authorization).
- **Control Classes**: `PredictionService` (encapsulates the logic for making predictions using the ML model), `UserService` (manages user-related operations).

### 5. Sequence Diagrams

![alt text](SequenceDiagrams.png)

### 6. Initial Dialog Map

The initial dialog map will outline the flow of interaction from the user's perspective, focusing on the web app's backend endpoints:

- **/submit-parameters** (POST): Endpoint for users to submit parameters for prediction.
- **/get-prediction** (GET): Endpoint to retrieve the latest prediction or a specific prediction by ID.
- **/update-model** (POST): Secure endpoint for admins to update the ML model (optional based on use case).

![alt text](DialogMap.png)
