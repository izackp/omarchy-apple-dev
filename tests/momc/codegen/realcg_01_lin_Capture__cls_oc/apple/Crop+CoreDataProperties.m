//
//  Crop+CoreDataProperties.m
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

#import "Crop+CoreDataProperties.h"

@implementation Crop (CoreDataProperties)

+ (NSFetchRequest<Crop *> *)fetchRequest {
	return [NSFetchRequest fetchRequestWithEntityName:@"Crop"];
}

@dynamic bottomRightX;
@dynamic bottomRightY;
@dynamic hasSet;
@dynamic identifier;
@dynamic topLeftX;
@dynamic topLeftY;

@end
