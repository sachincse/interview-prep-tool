import React, { useState } from 'react';
import {
  Container,
  Typography,
  Grid,
  Card,
  CardContent,
  CardActions,
  Button,
  TextField,
  Dialog,
  DialogTitle,
  DialogContent,
  DialogActions,
  Fab,
  Box,
} from '@mui/material';
import { Add as AddIcon, Edit as EditIcon, Delete as DeleteIcon } from '@mui/icons-material';

// Mock data
const mockCompanies = [
  {
    id: 1,
    name: 'Google',
    description: 'Leading technology company specializing in internet-related services.',
    website: 'https://google.com',
    jobCount: 5,
  },
  {
    id: 2,
    name: 'Microsoft',
    description: 'Global technology corporation that develops software and consumer electronics.',
    website: 'https://microsoft.com',
    jobCount: 3,
  },
  {
    id: 3,
    name: 'Amazon',
    description: 'Multinational technology company focusing on e-commerce and cloud computing.',
    website: 'https://amazon.com',
    jobCount: 4,
  },
];

export default function Companies() {
  const [companies, setCompanies] = useState(mockCompanies);
  const [openDialog, setOpenDialog] = useState(false);
  const [editCompany, setEditCompany] = useState(null);
  const [formData, setFormData] = useState({
    name: '',
    description: '',
    website: '',
  });

  const handleClickOpen = () => {
    setOpenDialog(true);
  };

  const handleClose = () => {
    setOpenDialog(false);
    setEditCompany(null);
    setFormData({ name: '', description: '', website: '' });
  };

  const handleEdit = (company) => {
    setEditCompany(company);
    setFormData({
      name: company.name,
      description: company.description,
      website: company.website,
    });
    setOpenDialog(true);
  };

  const handleDelete = (companyId) => {
    setCompanies(companies.filter(company => company.id !== companyId));
  };

  const handleSubmit = (e) => {
    e.preventDefault();
    if (editCompany) {
      // Update existing company
      setCompanies(companies.map(company =>
        company.id === editCompany.id
          ? { ...company, ...formData }
          : company
      ));
    } else {
      // Add new company
      setCompanies([
        ...companies,
        {
          id: companies.length + 1,
          ...formData,
          jobCount: 0,
        },
      ]);
    }
    handleClose();
  };

  return (
    <Container maxWidth="xl">
      <Box sx={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', mb: 4 }}>
        <Typography variant="h4" gutterBottom>
          Companies
        </Typography>
        <Fab
          color="primary"
          aria-label="add"
          onClick={handleClickOpen}
          variant="extended"
          size="medium"
        >
          <AddIcon sx={{ mr: 1 }} />
          Add Company
        </Fab>
      </Box>

      <Grid container spacing={3}>
        {companies.map((company) => (
          <Grid item xs={12} md={6} lg={4} key={company.id}>
            <Card>
              <CardContent>
                <Typography variant="h6" gutterBottom>
                  {company.name}
                </Typography>
                <Typography variant="body2" color="textSecondary" paragraph>
                  {company.description}
                </Typography>
                <Typography variant="body2">
                  Website: <a href={company.website} target="_blank" rel="noopener noreferrer">
                    {company.website}
                  </a>
                </Typography>
                <Typography variant="body2" sx={{ mt: 1 }}>
                  Open Positions: {company.jobCount}
                </Typography>
              </CardContent>
              <CardActions>
                <Button
                  size="small"
                  startIcon={<EditIcon />}
                  onClick={() => handleEdit(company)}
                >
                  Edit
                </Button>
                <Button
                  size="small"
                  color="error"
                  startIcon={<DeleteIcon />}
                  onClick={() => handleDelete(company.id)}
                >
                  Delete
                </Button>
              </CardActions>
            </Card>
          </Grid>
        ))}
      </Grid>

      <Dialog open={openDialog} onClose={handleClose}>
        <form onSubmit={handleSubmit}>
          <DialogTitle>{editCompany ? 'Edit Company' : 'Add New Company'}</DialogTitle>
          <DialogContent>
            <TextField
              autoFocus
              margin="dense"
              label="Company Name"
              type="text"
              fullWidth
              value={formData.name}
              onChange={(e) => setFormData({ ...formData, name: e.target.value })}
              required
            />
            <TextField
              margin="dense"
              label="Description"
              type="text"
              fullWidth
              multiline
              rows={4}
              value={formData.description}
              onChange={(e) => setFormData({ ...formData, description: e.target.value })}
            />
            <TextField
              margin="dense"
              label="Website"
              type="url"
              fullWidth
              value={formData.website}
              onChange={(e) => setFormData({ ...formData, website: e.target.value })}
            />
          </DialogContent>
          <DialogActions>
            <Button onClick={handleClose}>Cancel</Button>
            <Button type="submit" variant="contained">
              {editCompany ? 'Update' : 'Add'}
            </Button>
          </DialogActions>
        </form>
      </Dialog>
    </Container>
  );
}