# Final Project Reflection

For my final project, I decided to add exponentiation and modulus
to the calculator application from Module 14. I chose these features
because I wanted to extend the existing application and practice
working with both the backend and frontend.

At first, I thought adding two calculation types would be fairly
simple. However, I realized that I also needed to update the
SQLAlchemy models, Pydantic validation, frontend options, calculation
preview, and automated tests. This helped me better understand how
different components of a web application work together.

One challenge I encountered was setting up my local development
environment. My default Python version was 3.14, while the project
used Python 3.11. I solved this problem by creating a separate Conda
environment. I also experienced a compatibility issue between
Playwright and my Ubuntu version, which took some time to resolve.

Another interesting issue occurred during testing. One of the
existing integration tests expected modulus to be an unsupported
calculation type. Since I had added modulus as a new feature, the
test failed. I changed the test to use an unsupported operation
so that it could continue checking the original error-handling
behavior.

After fixing the issue, I completed the local test run with
136 passed tests, one skipped test, and 86% overall code coverage.

Throughout this course, I became more comfortable using GitHub,
Docker, automated testing, and CI/CD pipelines. Before taking this
course, I usually focused more on whether my code could produce
the correct result. Now I pay more attention to testing, error
handling, maintainability, and deployment.

Overall, this project helped me connect many of the concepts
introduced throughout the semester. I believe these skills will
also be useful for my future research projects, especially when
I need to develop reproducible applications and experiments.
