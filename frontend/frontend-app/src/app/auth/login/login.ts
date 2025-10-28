import { Component } from '@angular/core';
import { Router } from '@angular/router';
import { FormsModule } from '@angular/forms';
import { CommonModule } from '@angular/common';

@Component({
  selector: 'app-login',
  standalone: true, // ✅ makes it independent of NgModules
  imports: [CommonModule, FormsModule],
  templateUrl: './login.html',
  styleUrls: ['./login.css']
})
export class Login {
  username = '';
  password = '';
  role = 'staff';
  errorMessage = '';

  constructor(private router: Router) {}

  onLogin() {
    if (
      (this.username === 'admin' && this.password === 'admin') ||
      (this.username === 'auditor' && this.password === 'auditor') ||
      (this.username === 'staff' && this.password === 'staff')
    ) {
      localStorage.setItem('userRole', this.role);
      this.router.navigate(['/dashboard/dashboard']);
    } else {
      this.errorMessage = 'Invalid username or password';
    }
  }
}
