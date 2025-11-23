package routes

import (
	"github.com/gorilla/mux"
	"github.com/naturebrain/cloud-monorepo/backend/api/handlers"
	"github.com/naturebrain/cloud-monorepo/backend/api/middleware"
)

// RegisterRoutes registers all API routes
func RegisterRoutes(router *mux.Router) {
	// Apply middleware
	router.Use(middleware.LoggingMiddleware)
	router.Use(middleware.CORSMiddleware)

	// API v1 routes
	v1 := router.PathPrefix("/api/v1").Subrouter()

	// Health check
	router.HandleFunc("/health", handlers.HealthHandler).Methods("GET")
	router.HandleFunc("/", handlers.RootHandler).Methods("GET")

	// Example API routes
	v1.HandleFunc("/", handlers.RootHandler).Methods("GET")
}

