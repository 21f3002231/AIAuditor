import { Component } from '@angular/core';
import { TitleCasePipe, NgIf, NgFor } from '@angular/common';

@Component({
  selector: 'app-dashboard',
  standalone: true,
  templateUrl: './main.html',
  styleUrls: ['./main.css'],
  imports: [TitleCasePipe, NgFor]
})
export class Main {
  userRole = localStorage.getItem('userRole') || 'staff';

  cards = [
    { title: 'Compliance Score', value: '92%', color: '#38a169' },
    { title: 'Open Alerts', value: '3', color: '#e53e3e' },
    { title: 'Reports Generated', value: '12', color: '#3182ce' }
  ];
}
