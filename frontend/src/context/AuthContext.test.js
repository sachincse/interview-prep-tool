import React from 'react';
import { render, screen, waitFor, act } from '@testing-library/react';
import { AuthProvider, useAuth } from './AuthContext';
import { auth as authApi } from '../utils/api';

// Mock the API module
jest.mock('../utils/api', () => ({
  auth: {
    login: jest.fn(),
    register: jest.fn(),
    getCurrentUser: jest.fn(),
  },
}));

// Test component to expose auth context
const TestComponent = () => {
  const auth = useAuth();
  return (
    <div>
      <div data-testid="user">{JSON.stringify(auth.user)}</div>
      <div data-testid="loading">{auth.loading.toString()}</div>
      <div data-testid="error">{auth.error || ''}</div>
      <button onClick={() => auth.login('test@example.com', 'password')}>
        Login
      </button>
      <button onClick={() => auth.register('test', 'test@example.com', 'password')}>
        Register
      </button>
      <button onClick={auth.logout}>Logout</button>
    </div>
  );
};

describe('AuthContext', () => {
  beforeEach(() => {
    localStorage.clear();
    jest.clearAllMocks();
  });

  test('provides initial auth state', () => {
    render(
      <AuthProvider>
        <TestComponent />
      </AuthProvider>
    );

    expect(screen.getByTestId('user')).toHaveTextContent('');
    expect(screen.getByTestId('loading')).toHaveTextContent('false');
    expect(screen.getByTestId('error')).toHaveTextContent('');
  });

  test('checks for existing token on mount', async () => {
    localStorage.setItem('token', 'test-token');
    const mockUser = { id: 1, username: 'test' };
    authApi.getCurrentUser.mockResolvedValueOnce({ data: mockUser });

    render(
      <AuthProvider>
        <TestComponent />
      </AuthProvider>
    );

    await waitFor(() => {
      expect(screen.getByTestId('user')).toHaveTextContent(JSON.stringify(mockUser));
    });
  });

  test('handles login success', async () => {
    const mockResponse = {
      data: {
        access_token: 'test-token',
        user: { id: 1, username: 'test' },
      },
    };
    authApi.login.mockResolvedValueOnce(mockResponse);

    render(
      <AuthProvider>
        <TestComponent />
      </AuthProvider>
    );

    await act(async () => {
      screen.getByText('Login').click();
    });

    await waitFor(() => {
      expect(localStorage.setItem).toHaveBeenCalledWith('token', 'test-token');
      expect(screen.getByTestId('user')).toHaveTextContent(
        JSON.stringify(mockResponse.data.user)
      );
    });
  });

  test('handles login failure', async () => {
    const errorMessage = 'Invalid credentials';
    authApi.login.mockRejectedValueOnce({
      response: { data: { error: errorMessage } },
    });

    render(
      <AuthProvider>
        <TestComponent />
      </AuthProvider>
    );

    await act(async () => {
      screen.getByText('Login').click();
    });

    await waitFor(() => {
      expect(screen.getByTestId('error')).toHaveTextContent(errorMessage);
    });
  });

  test('handles registration success', async () => {
    const mockResponse = {
      data: {
        access_token: 'test-token',
        user: { id: 1, username: 'test' },
      },
    };
    authApi.register.mockResolvedValueOnce(mockResponse);

    render(
      <AuthProvider>
        <TestComponent />
      </AuthProvider>
    );

    await act(async () => {
      screen.getByText('Register').click();
    });

    await waitFor(() => {
      expect(localStorage.setItem).toHaveBeenCalledWith('token', 'test-token');
      expect(screen.getByTestId('user')).toHaveTextContent(
        JSON.stringify(mockResponse.data.user)
      );
    });
  });

  test('handles registration failure', async () => {
    const errorMessage = 'Username already exists';
    authApi.register.mockRejectedValueOnce({
      response: { data: { error: errorMessage } },
    });

    render(
      <AuthProvider>
        <TestComponent />
      </AuthProvider>
    );

    await act(async () => {
      screen.getByText('Register').click();
    });

    await waitFor(() => {
      expect(screen.getByTestId('error')).toHaveTextContent(errorMessage);
    });
  });

  test('handles logout', () => {
    localStorage.setItem('token', 'test-token');

    render(
      <AuthProvider>
        <TestComponent />
      </AuthProvider>
    );

    screen.getByText('Logout').click();

    expect(localStorage.removeItem).toHaveBeenCalledWith('token');
    expect(screen.getByTestId('user')).toHaveTextContent('');
  });
});