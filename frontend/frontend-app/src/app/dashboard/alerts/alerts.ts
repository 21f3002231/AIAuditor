import { Component, OnInit } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { CommonModule, UpperCasePipe } from '@angular/common';

@Component({
  selector: 'app-alerts',
  templateUrl: './alerts.html',
  styleUrls: ['./alerts.css'],
  standalone: true,
  imports: [CommonModule, UpperCasePipe]
})
export class AlertsComponent  implements OnInit {
  alerts: any[] = [];

  constructor(private http: HttpClient) {}

  ngOnInit() {
    this.loadAlerts();
  }

  loadAlerts() {
  this.http.get('http://127.0.0.1:5000/api/alerts').subscribe({
    next: (data: any) => {
      console.log('✅ Alerts data received:', data);
      this.alerts = data;
    },
    error: err => console.error('❌ Error loading alerts:', err)
  });
}

}
