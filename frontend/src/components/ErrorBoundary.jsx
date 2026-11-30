import { Component } from 'react';

export default class ErrorBoundary extends Component {
  constructor(props) {
    super(props);
    this.state = { error: null };
  }

  static getDerivedStateFromError(error) {
    return { error };
  }

  componentDidCatch(error, info) {
    console.error('Unhandled UI error:', error, info);
  }

  handleReturn = () => {
    window.location.assign('/dashboard');
  };

  render() {
    if (!this.state.error) {
      return this.props.children;
    }

    return (
      <main className="page">
        <div className="container">
          <div className="workspace-card">
            <p className="page-eyebrow">Something went wrong</p>
            <h1>We could not open this page.</h1>
            <p>Your saved data has not been deleted. Return to your dashboard and try again.</p>
            <p className="field-error">{this.state.error.message || 'Unknown application error.'}</p>
            <button type="button" className="btn btn-primary" onClick={this.handleReturn}>
              Return to dashboard
            </button>
          </div>
        </div>
      </main>
    );
  }
}
