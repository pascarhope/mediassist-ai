import { useEffect, useState } from "react";
import Chatbot from "./Chatbot";
import api from "./api/axios";
import "./App.css";

function App() {

    const [categories, setCategories] = useState([]);
    const [articles, setArticles] = useState([])
    const [selectedCategory, setSelectedCategory] = useState("all");
    const [loading, setLoading] = useState(true);
    const [error, setError] = useState(null);
    const [searchTerm, setSearchTerm] = useState("");
    const [isSearching, setIsSearching] = useState(false)

    useEffect(() => {

        const fetchData = async () => {

            try {
                const [categoryResponse, articlesResponce] = await Promise.all([api.get("categories/"), api.get("articles/")])
                setCategories(categoryResponse.data);
                setArticles(articlesResponce.data);

            } catch (error) {
                console.error("Error fetching data:", error);
                setError("Unable to load healthcare information.");

            } finally {
                setLoading(false);
            }
        };

        fetchData();

    }, []);

    const handleArticleSearch = async (query) => {
        setIsSearching(true)
        setError(null)

        try {
            const response = await api.get("articles/", {
                params: query.trim() ? { search: query.trim() } : {}
            });
            setArticles(response.data);
            setSelectedCategory("all");
        }
        catch (error) {
            console.error("Error searching articles:", error);
            setError("Unable to search healthcare articles.");

        } finally {
            setIsSearching(false);
        }
    }

    const filteredArticles = selectedCategory == "all" ? articles : articles.filter((article) => article.category == Number(selectedCategory))

    if (loading) {
        return <h2>Loading categories...</h2>;
    }

    if (error) {
        return <p>{error}</p>;
    }

    
return (
    <div className="container">
        <header className="hero">
            <div>
                <span className="eyebrow">YOUR HEALTH INFORMATION COMPANION</span>
                <h1>MediAssist AI</h1>
                <p>
                    Explore healthcare information, learn about common
                    health topics and find helpful guidance.
                </p>
            </div>
        </header>
        <Chatbot />

        <main>
            <section className="search-section">
                <h2>What would you like to know?</h2>

                <form
                    className="search-form"
                    onSubmit={(event) => {
                        event.preventDefault();
                        handleArticleSearch(searchTerm);
                    }}
                >
                    <input
                        type="search"
                        placeholder="Search healthcare articles..."
                        value={searchTerm}
                        onChange={(event) =>
                            setSearchTerm(event.target.value)
                        }
                    />

                    <button type="submit" disabled={isSearching}>
                        {isSearching ? "Searching..." : "Search"}
                    </button>

                    <button
                        type="button"
                        className="clear-button"
                        onClick={() => {
                            setSearchTerm("");
                            handleArticleSearch("");
                        }}
                    >
                        Clear
                    </button>
                </form>
            </section>

            <section className="categories-section">
                <h2>Browse Categories</h2>

                <div className="category-list">
                    <button
                        className={
                            selectedCategory === "all" ? "active" : ""
                        }
                        onClick={() => setSelectedCategory("all")}
                    >
                        All Articles
                    </button>

                    {categories.map((category) => (
                        <button
                            key={category.id}
                            className={
                                selectedCategory === String(category.id)
                                    ? "active"
                                    : ""
                            }
                            onClick={() =>
                                setSelectedCategory(String(category.id))
                            }
                        >
                            {category.name}
                        </button>
                    ))}
                </div>
            </section>

            <section className="articles-section">
                <div className="section-heading">
                    <div>
                        <h2>Healthcare Articles</h2>
                        <p>Explore information from our knowledge base.</p>
                    </div>

                    <span className="article-count">
                        {filteredArticles.length} articles
                    </span>
                </div>

                {filteredArticles.length === 0 ? (
                    <p className="empty-message">
                        No articles found. Try another search or category.
                    </p>
                ) : (
                    <div className="article-grid">
                        {filteredArticles.map((article) => (
                            <article
                                className="article-card"
                                key={article.id}
                            >
                                <span className="article-label">
                                    HEALTH INFORMATION
                                </span>

                                <h3>{article.title}</h3>

                                <p>{article.content}</p>
                            </article>
                        ))}
                    </div>
                )}
            </section>
        </main>

        <footer>
            <p>MediAssist AI · Healthcare information for educational purposes.</p>
        </footer>
    </div>
);

}

export default App;