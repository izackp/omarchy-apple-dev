//
//  Log+CoreDataProperties.m
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

#import "Log+CoreDataProperties.h"

@implementation Log (CoreDataProperties)

+ (NSFetchRequest<Log *> *)fetchRequest {
	return [NSFetchRequest fetchRequestWithEntityName:@"Log"];
}

@dynamic delta;
@dynamic tags;
@dynamic x;
@dynamic kappa;
@dynamic _u;

@end
