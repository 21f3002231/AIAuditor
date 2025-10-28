import { ComponentFixture, TestBed } from '@angular/core/testing';

import { RulesSops } from './rules-sops';

describe('RulesSops', () => {
  let component: RulesSops;
  let fixture: ComponentFixture<RulesSops>;

  beforeEach(async () => {
    await TestBed.configureTestingModule({
      imports: [RulesSops]
    })
    .compileComponents();

    fixture = TestBed.createComponent(RulesSops);
    component = fixture.componentInstance;
    fixture.detectChanges();
  });

  it('should create', () => {
    expect(component).toBeTruthy();
  });
});
