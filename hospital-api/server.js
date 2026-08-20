import path from 'path'
import { fileURLToPath } from 'url'
import express from 'express'
import cors from 'cors'
import dotenv from 'dotenv'
import connectDB from './config/db.js'
import authRoutes from './routes/authRoutes.js'
import userRoutes from './routes/userRoutes.js'
import patientRoutes from './routes/patientRoutes.js'
import queueRoutes from './routes/queueRoutes.js'
import billingRoutes from './routes/billing.js'
import paymentRoutes from './routes/paymentRoutes.js'
import pharmacyRoutes from './routes/pharmacy.js'
import labReportRoutes from './routes/lab.js'
import appointmentRoutes from './routes/appointmentRoutes.js'
import doctorRoutes from './routes/doctorRoutes.js'
import reportsRoutes from './routes/reportsRoutes.js'
import settingsRoutes from './routes/settingsRoutes.js'

dotenv.config()

const __filename = fileURLToPath(import.meta.url)
const __dirname = path.dirname(__filename)

const app = express()
const PORT = process.env.PORT || 5000

app.use(cors({
  origin: true,
  credentials: true,
}))
app.use(express.json())

// Serve static frontend files
app.use(express.static(path.join(__dirname, 'public')))

const dbConnected = await connectDB()

if (dbConnected) {
  app.use('/api/auth', authRoutes)
  app.use('/api/users', userRoutes)
  app.use('/api/patients', patientRoutes)
  app.use('/api/appointments', appointmentRoutes)
  app.use('/api/doctors', doctorRoutes)
  app.use('/api/queue', queueRoutes)
  app.use('/api/bills', billingRoutes)
  app.use('/api/reports', reportsRoutes)
  app.use('/api/settings', settingsRoutes)
  app.use('/api', paymentRoutes)
  app.use('/api/medicines', pharmacyRoutes)
  app.use('/api/lab-reports', labReportRoutes)
  app.use('/api/labreports', labReportRoutes)
} else {
  console.error('MongoDB unavailable. API routes were not mounted.')
}

// Fallback for SPA routing to index.html
app.get('*', (req, res, next) => {
  if (req.path.startsWith('/api')) {
    return next()
  }
  res.sendFile(path.join(__dirname, 'public', 'index.html'))
})

const server = app.listen(PORT, () => {
  console.log(`Hospital Management System running at http://localhost:${PORT}`)
})

globalThis.__hospitalApiServer = server

