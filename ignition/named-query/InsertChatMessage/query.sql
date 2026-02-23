   
    INSERT INTO ChatHistory 
    (sender, message, "isOperator", created_at)
VALUES 
    (:sender, :message, :isOperator, :created_at)