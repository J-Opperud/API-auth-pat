https://platform.openai.com/docs/api-reference/authentication

- What authentication method does it use?

accepts bearer credentials from API keys or from short-lived access tokens.

- Where does the credential go (header, query parameter, or something else)?

In the HTTP Authorization request header.

- What header name does it use?

Authorization

- What happens if you make a request without authentication?

The OpenAI documentation says credentials are required for API requests, but the authentication page doesn't explicitly give the unauthenticated response status in the section.
In HTTP terms, you'd generally expect an authentication failure such as 401 Unauthorized.

https://docs.github.com/en/rest/authentication

- What authentication method does it use?

use Authorization: Bearer or Authorization: token to pass a token. However, if you are passing a JSON web token (JWT), you must use Authorization: Bearer.

- Where does the credential go (header, query parameter, or something else)?

--header "X-GitHub-Api-Version: 2026-03-10"

- What header name does it use?

Authorization

- What happens if you make a request without authentication?

Many REST API endpoints require authentication or return additional information if you are authenticated. Additionally, you can make more requests per hour when you are authenticated.
If you try to use a REST API endpoint without a token or with a token that has insufficient permissions, you will receive a 404 Not Found or 403 Forbidden response. Authenticating with invalid credentials will initially return a 401 Unauthorized response.
