import React from 'react';
import { Box, Text, Heading, VStack, Button, Link } from '@chakra-ui/react';

function App() {
  return (
    <Box textAlign="center" fontSize="xl" p={4}>
      <VStack minH="100vh" spacing={8} alignItems="center" justifyContent="center">
        <Heading as="h1" size="2xl" color="brand.500">
          Welcome to Interview Prep Tool
        </Heading>
        <Text>
          Your ultimate companion for interview preparation and performance analysis.
        </Text>
        <Button colorScheme="brand" size="lg">
          Get Started
        </Button>
        <Link href="http://localhost:5000/api" isExternal color="brand.500">
          Check Backend API Status
        </Link>
      </VStack>
    </Box>
  );
}

export default App;