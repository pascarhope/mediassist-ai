
import { useState } from "react";
import api from "./api/axios";
import "./Chatbot.css";

function Chatbot() {
    const [question, setQuestion] = useState("");
    const [messages, setMessages] = useState([
        {
            role: "assistant",
            text: "Hello! I'm MediAssist. Ask me a healthcare question and I'll search our knowledge base for relevant information."
        }
    ]);

    const [isLoading, setIsLoading] = useState(false);
    const [error, setError] = useState("");

    const handleSubmit = async (event) => {
        event.preventDefault();

        const trimmedQuestion = question.trim();

        if (!trimmedQuestion || isLoading) {
            return;
        }

        // Display the user's question.
        setMessages((previousMessages) => [
            ...previousMessages,
            {
                role: "user",
                text: trimmedQuestion
            }
        ]);

        setQuestion("");
        setError("");
        setIsLoading(true);

        try {
            // Send the question to the Django API.
            const response = await api.post("chat/", {
                question: trimmedQuestion
            });

            // Display the chatbot's response.
            setMessages((previousMessages) => [
                ...previousMessages,
                {
                    role: "assistant",
                    data: response.data
                }
            ]);

        } catch (error) {
            console.error("Chatbot request failed:", error);

            setError(
                "Unable to reach MediAssist. Please try again."
            );

        } finally {
            setIsLoading(false);
        }
    };

    return (
        <div className="chatbot">

            <div className="chatbot-header">
                <div>
                    <h2>Ask MediAssist</h2>
                    <p>Your healthcare information assistant</p>
                </div>

                <span className="status-indicator">
                    Online
                </span>
            </div>

            <div className="chat-messages" aria-live="polite">

                {messages.map((message, index) => (
                    <div
                        key={index}
                        className={`chat-message ${message.role}`}
                    >
                        {message.role === "user" ? (
                            <p>{message.text}</p>
                        ) : (
                            <div className="assistant-content">

                                <p>
                                    {message.text || message.data?.message}
                                </p>

                                {message.data?.results?.length > 0 && (
                                    <div className="chat-results">
                                        <h3>Related healthcare articles</h3>

                                        {message.data.results.map((article) => (
                                            <article
                                                key={article.id}
                                                className="chat-result-card"
                                            >
                                                <span>
                                                    {article.category}
                                                </span>

                                                <h4>{article.title}</h4>

                                                <p>{article.content}</p>

                                                {article.source_url && (
                                                    <a
                                                        href={article.source_url}
                                                        target="_blank"
                                                        rel="noopener noreferrer"
                                                    >
                                                        View source
                                                    </a>
                                                )}
                                            </article>
                                        ))}
                                    </div>
                                )}

                                {message.data?.disclaimer && (
                                    <p className="chat-disclaimer">
                                        {message.data.disclaimer}
                                    </p>
                                )}

                                {message.data?.emergency_notice && (
                                    <p className="emergency-notice">
                                        {message.data.emergency_notice}
                                    </p>
                                )}
                            </div>
                        )}
                    </div>
                ))}

                {isLoading && (
                    <div className="chat-message assistant">
                        Searching healthcare information...
                    </div>
                )}

            </div>

            {error && (
                <p className="chat-error">{error}</p>
            )}

            <form
                className="chat-input-form"
                onSubmit={handleSubmit}
            >
                <input
                    type="text"
                    value={question}
                    onChange={(event) =>
                        setQuestion(event.target.value)
                    }
                    placeholder="Ask a healthcare question..."
                    maxLength={500}
                    disabled={isLoading}
                />

                <button
                    type="submit"
                    disabled={!question.trim() || isLoading}
                >
                    {isLoading ? "Sending..." : "Send"}
                </button>
            </form>

            <p className="chat-footer">
                MediAssist provides educational information, not medical diagnoses.
            </p>

        </div>
    );
}

export default Chatbot;
