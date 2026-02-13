#!/bin/bash
echo "Setting up Frontend..."

# Initialize Next.js app
npx -y create-next-app@latest frontend --typescript --tailwind --eslint --no-src-dir --app --import-alias "@/*" --use-npm

# Navigate to frontend directory
cd frontend

# Install dependencies including Three.js and Framer Motion
echo "Installing dependencies..."
npm install lucide-react three @types/three @react-three/fiber @react-three/drei framer-motion clsx tailwind-merge

echo "Frontend setup complete!"
echo "To run the frontend:"
echo "cd frontend"
echo "npm run dev"
