# Architecture Overview of `src/` Directory

This document outlines the intended purpose and contents of each subdirectory within the `src/` directory of the project.

## Directory Structure

*   `src/dependencies/`
*   `src/external/`
*   `src/models/`
*   `src/repository/`
*   `src/utils/`
*   `src/v1/`
    *   `src/v1/item/`
        *   `src/v1/item/models/`
        *   `src/v1/item/services/`

## Folder Descriptions

### `src/dependencies/`
This directory contains modules for dependency injection, managing common dependencies, and potentially reusable components that can be injected across different parts of the application.

### `src/external/`
This directory is for integrating with external services (external APIs, ...)

### `src/models/`
This directory is for defining shared data models (e.g., Pydantic models) that are used across multiple parts of the application, particularly for API schemas for request/response validation.

### `src/repository/`
This directory is responsible for data access logic, abstracting the database interactions.

### `src/utils/`
This directory contains general utility functions and helper modules that are not specific to any particular feature or domain but are useful across the application.

### `src/v1/`
This directory represents version 1 of the API endpoints and their associated logic. Each subdirectory within `v1/` corresponds to a major feature or resource.
*   **`src/v1/item/`**: Handles API endpoints and business logic related to the feature.
    *   **`src/v1/item/models/`**: Defines data models specific to the feature, this is mainly for request/response schema for validation.
    *   **`src/v1/item/services/`**: Contains the business logic and operations for the feature.
    *   **`src/v1/item/item.py`**: Contains the HTTP layer with the several endpoints related to the feature.
