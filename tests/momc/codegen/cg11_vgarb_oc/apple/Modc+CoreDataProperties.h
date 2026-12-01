//
//  Modc+CoreDataProperties.h
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

#import "Mymod.Modc+CoreDataClass.h"


NS_ASSUME_NONNULL_BEGIN

@interface Modc (CoreDataProperties)

+ (NSFetchRequest<Modc *> *)fetchRequest NS_SWIFT_NAME(fetchRequest());

@property (nullable, nonatomic, copy) NSString *n;
@property (nullable, nonatomic, retain) Kid *k;

@end

NS_ASSUME_NONNULL_END
