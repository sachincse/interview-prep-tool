import React from 'react';
import {
  Box,
  Container,
  Grid,
  Card,
  CardContent,
  Typography,
  Paper,
  LinearProgress,
} from '@mui/material';
import {
  Assignment as AssignmentIcon,
  Business as BusinessIcon,
  DateRange as DateRangeIcon,
  NoteAdd as NoteAddIcon,
} from '@mui/icons-material';

// Mock data for demonstration
const stats = [
  {
    title: 'Upcoming Interviews',
    value: '3',
    icon: DateRangeIcon,
    color: '#1976d2',
  },
  {
    title: 'Total Notes',
    value: '24',
    icon: NoteAddIcon,
    color: '#2e7d32',
  },
  {
    title: 'Companies Tracked',
    value: '8',
    icon: BusinessIcon,
    color: '#9c27b0',
  },
  {
    title: 'Interview Tasks',
    value: '12',
    icon: AssignmentIcon,
    color: '#ed6c02',
  },
];

const upcomingInterviews = [
  {
    company: 'Google',
    role: 'Senior Software Engineer',
    date: '2025-09-25',
    round: 'Technical Round',
  },
  {
    company: 'Microsoft',
    role: 'Full Stack Developer',
    date: '2025-09-27',
    round: 'Initial Screening',
  },
  {
    company: 'Amazon',
    role: 'Solutions Architect',
    date: '2025-09-30',
    round: 'System Design',
  },
];

const recentNotes = [
  {
    title: 'System Design Interview Prep',
    date: '2025-09-22',
    progress: 75,
  },
  {
    title: 'JavaScript Concepts Review',
    date: '2025-09-21',
    progress: 90,
  },
  {
    title: 'Behavioral Questions',
    date: '2025-09-20',
    progress: 60,
  },
];

export default function Dashboard() {
  return (
    <Container maxWidth="xl">
      <Box sx={{ mb: 4 }}>
        <Typography variant="h4" gutterBottom>
          Dashboard
        </Typography>
      </Box>

      {/* Statistics Cards */}
      <Grid container spacing={3} sx={{ mb: 4 }}>
        {stats.map((stat) => (
          <Grid item xs={12} sm={6} md={3} key={stat.title}>
            <Card>
              <CardContent>
                <Box sx={{ display: 'flex', alignItems: 'center', mb: 1 }}>
                  <Box
                    sx={{
                      backgroundColor: stat.color + '20',
                      borderRadius: '50%',
                      p: 1,
                      mr: 2,
                    }}
                  >
                    <stat.icon sx={{ color: stat.color }} />
                  </Box>
                  <Typography variant="h5">{stat.value}</Typography>
                </Box>
                <Typography color="textSecondary">{stat.title}</Typography>
              </CardContent>
            </Card>
          </Grid>
        ))}
      </Grid>

      {/* Main Content */}
      <Grid container spacing={3}>
        {/* Upcoming Interviews */}
        <Grid item xs={12} md={8}>
          <Paper sx={{ p: 2 }}>
            <Typography variant="h6" gutterBottom>
              Upcoming Interviews
            </Typography>
            <Box>
              {upcomingInterviews.map((interview, index) => (
                <Card
                  key={index}
                  sx={{ mb: 2, '&:last-child': { mb: 0 } }}
                  variant="outlined"
                >
                  <CardContent>
                    <Grid container spacing={2}>
                      <Grid item xs={12} sm={8}>
                        <Typography variant="subtitle1" sx={{ fontWeight: 'bold' }}>
                          {interview.company}
                        </Typography>
                        <Typography variant="body2" color="textSecondary">
                          {interview.role}
                        </Typography>
                      </Grid>
                      <Grid item xs={12} sm={4} sx={{ textAlign: 'right' }}>
                        <Typography variant="body2">{interview.date}</Typography>
                        <Typography variant="body2" color="primary">
                          {interview.round}
                        </Typography>
                      </Grid>
                    </Grid>
                  </CardContent>
                </Card>
              ))}
            </Box>
          </Paper>
        </Grid>

        {/* Recent Notes */}
        <Grid item xs={12} md={4}>
          <Paper sx={{ p: 2 }}>
            <Typography variant="h6" gutterBottom>
              Recent Notes
            </Typography>
            <Box>
              {recentNotes.map((note, index) => (
                <Card
                  key={index}
                  sx={{ mb: 2, '&:last-child': { mb: 0 } }}
                  variant="outlined"
                >
                  <CardContent>
                    <Typography variant="subtitle1" gutterBottom>
                      {note.title}
                    </Typography>
                    <Typography variant="body2" color="textSecondary" gutterBottom>
                      {note.date}
                    </Typography>
                    <Box sx={{ display: 'flex', alignItems: 'center' }}>
                      <Box sx={{ width: '100%', mr: 1 }}>
                        <LinearProgress
                          variant="determinate"
                          value={note.progress}
                        />
                      </Box>
                      <Box sx={{ minWidth: 35 }}>
                        <Typography variant="body2" color="textSecondary">
                          {`${Math.round(note.progress)}%`}
                        </Typography>
                      </Box>
                    </Box>
                  </CardContent>
                </Card>
              ))}
            </Box>
          </Paper>
        </Grid>
      </Grid>
    </Container>
  );
}