INSERT INTO profile (name, email, education, work, github, linkedin, portfolio)
VALUES (
    "Shivansh Agarwal",
    "shivansh@example.com",
    "B.Sc. Computer Science",
    "Backend Engineer at XYZ",
    "https://github.com/shivansh",
    "https://linkedin.com/in/shivansh",
    "https://shivansh.dev"
);

INSERT INTO skills (name) VALUES ("Python"), ("FastAPI"), ("SQL"), ("React");

INSERT INTO projects (title, description, links)
VALUES 
("Me-API Playground", "Personal API playground project", "https://github.com/shivansh/me-api-playground"),
("Portfolio Website", "Personal portfolio built in React", "https://shivansh.dev");

INSERT INTO project_skills (project_id, skill_id)
VALUES 
(1, 1), (1, 2), (2, 4);

