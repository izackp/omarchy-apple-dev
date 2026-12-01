//
//  Weather+CoreDataProperties.m
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

#import "Weather+CoreDataProperties.h"

@implementation Weather (CoreDataProperties)

+ (NSFetchRequest<Weather *> *)fetchRequest {
	return [NSFetchRequest fetchRequestWithEntityName:@"Weather"];
}

@dynamic high;
@dynamic icon;
@dynamic low;
@dynamic station;

@end
