# Hospital API Authentication Workflow

This document summarizes the authentication and authorization flow implemented in the hospital management backend.
It is written as interview notes, so the focus is on what was built, how it works, and why each part exists.

## 1. What This Module Handles

The auth system covers:

- User signup
- User login
- JWT-based authentication
- Password hashing
- Role-based access control
- Forgot password and reset password
- User profile retrieval
- Admin-only user creation

## 2. Main Technologies Used

- `Express.js` for routing and API handling
- `MongoDB` with `Mongoose` for data storage
- `bcryptjs` for password hashing
- `jsonwebtoken` for JWT creation and verification
- `crypto` for password reset token generation and hashing
- `dotenv` for environment variables

## 3. Important Files

- [`hospital-api/controllers/authController.js`](./controllers/authController.js)
- [`hospital-api/models/User.js`](./models/User.js)
- [`hospital-api/middleware/authMiddleware.js`](./middleware/authMiddleware.js)
- [`hospital-api/middleware/roleMiddleware.js`](./middleware/roleMiddleware.js)
- [`hospital-api/routes/authRoutes.js`](./routes/authRoutes.js)
- [`hospital-api/utils/generateToken.js`](./utils/generateToken.js)
- [`hospital-api/utils/hashToken.js`](./utils/hashToken.js)
- [`hospital-api/server.js`](./server.js)
- [`hospital-api/.env.example`](./.env.example)

## 4. User Model

The `User` model stores:

- `name`
- `email`
- `password`
- `role`
- `resetPasswordToken`
- `resetPasswordExpires`

### Key design points

- `email` is unique and stored in lowercase
- `password` has `select: false`, so it is not returned by default
- `role` uses a fixed enum:
  - `admin`
  - `doctor`
  - `patient`
  - `receptionist`
  - `lab_technician`
  - `pharmacist`
- The default role is `patient`

### Password hashing

Before saving a user, the model runs a `pre('save')` hook:

- It checks whether the password was modified
- If yes, it generates a salt
- Then it hashes the password using `bcryptjs`

This means the real password is never stored in the database.

### Password verification

The model also includes a `comparePassword()` method:

- It compares the entered password with the hashed password in MongoDB
- This is used during login

## 5. Signup Flow

### Route

- `POST /api/auth/signup`

### Workflow

1. The frontend sends `name`, `email`, and `password`
2. The controller validates that all required fields exist
3. It checks whether the email already exists
4. It creates a new user
5. The role is forced to `patient` for public signup
6. A JWT is generated
7. The API returns:
   - token
   - user details

### Interview point

Public users cannot choose admin or staff roles during signup.
That prevents privilege escalation.

## 6. Login Flow

### Route

- `POST /api/auth/login`

### Workflow

1. The user sends `email` and `password`
2. The controller validates the request body
3. It finds the user by email
4. It explicitly selects the password field for comparison
5. It compares the entered password with the stored hashed password
6. If valid, a JWT is generated and returned

### Interview point

The password is normally hidden from queries because of `select: false`.
It is only selected during login when password verification is needed.

## 7. JWT Authentication

### Token generation

The token is created in [`utils/generateToken.js`](./utils/generateToken.js).

Payload includes:

- `id`
- `role`

Token settings:

- Signed with `JWT_SECRET`
- Expires using `JWT_EXPIRES_IN`

### Token usage

After signup or login:

- The backend returns the JWT
- The frontend stores it
- The frontend sends it in the `Authorization` header as:

```text
Bearer <token>
```

## 8. Protected Route Middleware

### File

- [`middleware/authMiddleware.js`](./middleware/authMiddleware.js)

### How it works

1. It reads the `Authorization` header
2. It checks for the `Bearer` prefix
3. It verifies the token using `JWT_SECRET`
4. It finds the user by decoded `id`
5. It attaches the user to `req.user`
6. It calls `next()`

### If something fails

- Missing token -> `401 Not authorized, token missing`
- Invalid token -> `401 Not authorized, token invalid`
- Deleted user -> `401 User no longer exists`

## 9. Role-Based Access Control

### File

- [`middleware/roleMiddleware.js`](./middleware/roleMiddleware.js)

### How it works

The `allowRoles(...allowedRoles)` middleware checks whether:

- `req.user` exists
- The user role is included in the allowed list

If not, the API returns:

- `403 Access denied for this role`

### Example

An admin-only route can be protected like this:

```js
router.get('/admin-only', protect, allowRoles('admin'), handler)
```

## 10. Forgot Password Flow

### Route

- `POST /api/auth/forgot-password`

### Workflow

1. The user enters their email
2. The backend finds the account
3. A reset token is generated with `crypto.randomBytes(32)`
4. The token is hashed before saving
5. The hashed token is stored in MongoDB
6. An expiry time is set for 15 minutes
7. The API returns a reset URL

### Security idea

The backend never stores the plain reset token.
Only the hashed version is saved in the database.

### Demo note

In this project, the reset link is returned in the response for learning purposes.
In a production app, this link should be sent by email.

## 11. Reset Password Flow

### Route

- `PATCH /api/auth/reset-password/:token`

### Workflow

1. The user opens the reset link
2. The frontend sends the new password and the token from the URL
3. The backend hashes the token from the URL
4. It looks for a user with:
   - matching hashed token
   - valid expiry time
5. If found, the password is updated
6. Reset token fields are cleared
7. A new JWT is returned

### Interview point

After a successful reset, the old reset token becomes unusable because it is removed from the database.

## 12. API Route Map

### Auth routes

- `POST /api/auth/signup`
- `POST /api/auth/login`
- `GET /api/auth/me`
- `POST /api/auth/forgot-password`
- `PATCH /api/auth/reset-password/:token`
- `GET /api/auth/admin-only`

### User admin route

- `POST /api/users`

This route is protected and intended for admins to create staff or other users with specific roles.

## 13. Environment Variables

Required variables from [`hospital-api/.env.example`](./.env.example):

```env
PORT=5000
MONGO_URI=mongodb://127.0.0.1:27017/hospital_management
JWT_SECRET=change_this_to_a_long_random_secret
JWT_EXPIRES_IN=7d
CLIENT_URL=http://localhost:5173
```

## 14. Where Auth Is Mounted

In [`server.js`](./server.js), the auth routes are mounted at:

```text
/api/auth
```

That means the login and signup endpoints are exposed through the `/api/auth` prefix.

## 15. End-to-End Flow Summary

### Signup

Frontend -> `POST /api/auth/signup` -> validate input -> create user -> hash password -> generate JWT -> return token

### Login

Frontend -> `POST /api/auth/login` -> find user -> compare password -> generate JWT -> return token

### Protected request

Frontend sends JWT -> `protect` middleware verifies token -> `req.user` is attached -> route handler runs

### Role-protected request

Frontend sends JWT -> `protect` verifies user -> `allowRoles()` checks permission -> route handler runs only if role matches

### Forgot/reset password

User submits email -> reset token is created and hashed -> reset link is generated -> user submits new password -> token is verified -> password is updated

## 16. Good Interview Talking Points

- I used `bcryptjs` so passwords are never stored in plain text
- I used JWT for stateless authentication
- I separated authentication and authorization into different middleware
- I forced public signup users to `patient` to prevent privilege escalation
- I used hashed reset tokens so even password-reset tokens are not stored in plain text
- I added role-based guards so different hospital staff can access only the routes they need

## 17. Short Explanation You Can Say In Interview

> "I implemented a complete auth system with signup, login, JWT, hashed passwords, role-based access, and forgot-password/reset-password support. Signup automatically assigns the patient role, login returns a signed JWT, protected routes use middleware to verify the token, and role middleware restricts access based on user role. For password reset, I generate a secure token, hash it before saving, and expire it after 15 minutes."

## 18. Notes For PDF Conversion

If you want this as a PDF later, this Markdown file can be converted into a PDF using any Markdown-to-PDF tool. 
For now, this file works as a clean interview handout and can also be opened directly in your editor.

