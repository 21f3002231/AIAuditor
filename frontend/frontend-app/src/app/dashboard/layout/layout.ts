import { Component } from '@angular/core';
import { Router, RouterOutlet, RouterLink, RouterLinkActive } from '@angular/router';
import { TitleCasePipe, NgIf } from '@angular/common';

@Component({
  selector: 'app-layout',
  standalone: true,
  imports: [RouterOutlet, RouterLink, RouterLinkActive, TitleCasePipe],
  templateUrl: './layout.html',
  styleUrls: ['./layout.css']
})
export class Layout {
  userRole = localStorage.getItem('userRole');

  constructor(private router: Router) {}

  logout() {
    localStorage.removeItem('userRole');
    this.router.navigate(['/login']);
  }
}
