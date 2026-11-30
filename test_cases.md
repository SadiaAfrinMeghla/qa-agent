ID: TC-01
Title: Successful login with valid credentials
Steps: 1. Navigate to the login page. 2. Enter a valid registered email. 3. Enter a valid password of at least 8 characters. 4. Click the login button.
Expected result: The user is successfully logged in and redirected to the account dashboard.

ID: TC-02
Title: Login with invalid email format
Steps: 1. Navigate to the login page. 2. Enter an invalid email format (e.g., "userexample.com"). 3. Enter a valid password. 4. Click the login button.
Expected result: The login fails, and an error message indicating invalid email format is displayed.

ID: TC-03
Title: Login with password shorter than 8 characters
Steps: 1. Navigate to the login page. 2. Enter a valid email. 3. Enter a password with fewer than 8 characters (e.g., "Abc123"). 4. Click the login button.
Expected result: The login fails, and an error message indicating the password requirements is displayed.

ID: TC-04
Title: Account lockout after 5 failed login attempts
Steps: 1. Navigate to the login page. 2. Enter a valid email and an incorrect password. 3. Click login. 4. Repeat steps 2-3 for a total of 5 failed attempts. 5. Attempt to log in one more time with correct credentials.
Expected result: After the 5th failed attempt, the account is locked for 15 minutes, and an appropriate lockout message is shown preventing login even with correct credentials.

ID: TC-05
Title: Login with unregistered email
Steps: 1. Navigate to the login page. 2. Enter an email address that is not registered in the system. 3. Enter a valid password. 4. Click the login button.
Expected result: The login fails, and a generic error message (e.g., invalid email or password) is displayed.

ID: TC-06
Title: Login with incorrect password for registered email
Steps: 1. Navigate to the login page. 2. Enter a valid registered email. 3. Enter an incorrect password that meets the 8-character length rule. 4. Click the login button.
Expected result: The login fails, and an error message indicating invalid credentials is displayed.

ID: TC-07
Title: Login with empty email and password fields
Steps: 1. Navigate to the login page. 2. Leave both email and password fields blank. 3. Click the login button.
Expected result: The login fails, and validation error messages are displayed for both required fields.

ID: TC-08
Title: Password boundary check - exactly 8 characters
Steps: 1. Navigate to the login page. 2. Enter a valid email. 3. Enter a password that is exactly 8 characters long. 4. Click the login button.
Expected result: The password meets the length requirement, and the user successfully logs in if the password is correct.