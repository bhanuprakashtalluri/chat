import { render, screen } from '@testing-library/react'
import { expect, test } from 'vitest'
import App from './App'

test('shows a preview without implying chat is available', () => {
  render(<App />)
  expect(screen.getByRole('heading', { name: 'AI Assistant Demo' })).toBeVisible()
  expect(screen.getByText('These features are not available in this preview yet.')).toBeVisible()
  expect(screen.queryByRole('textbox')).not.toBeInTheDocument()
})
